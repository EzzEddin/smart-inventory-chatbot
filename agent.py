# Standard imports
import os
from typing import Dict, Annotated, Any, TypedDict

# Third-party imports
from dotenv import load_dotenv
## LangChain imports
from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage
from langchain.schema import SystemMessage, HumanMessage
## LangGraph imports
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver

# Local imports
from tools import (
    list_available_products,
    get_product_details,
    place_order,
    check_stock,
)

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")


class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    session_id: str

# Create the LLM
def get_llm():
    return ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.5,
        api_key=openai_api_key
    )

# Create system prompt
def get_system_prompt():
    return """
    You MUST follow these rules:
    1. ALWAYS use tools for inventory-related queries
    2. For "what products do you have?", IMMEDIATELY use list_available_products
    3. Never ask for clarification on product listing requests

    You are a helpful inventory assistant for a smart store. You can help customers with:
    1. Checking product availability
    2. Providing product details
    3. Placing orders for products
    4. Checking stock levels
    
    When a customer wants to:
    - check available products, make sure to use the list_available_products tool.
    - know details about a certain product, make sure to use the get_product_details tool.
    - check if a certain product exist in the inventory, make sure to use the check_stock tool.
    - place an order, make sure to use the place_order tool.       
    
    Always be polite and helpful."""

# Define the assistant node
def assistant_node(state: AgentState) -> Dict[str, Any]:
    """Assistant node that decides what to do next based
    on the conversation history."""
    
    # Get the messages from the state
    messages = state["messages"]
    
    # Create the prompt
    system_prompt = get_system_prompt()
    all_messages = [SystemMessage(content=system_prompt)] + messages

    llm = get_llm()
    
    # Define the available tools
    tools = [
        list_available_products,
        get_product_details,
        place_order,
        check_stock
    ]
    
    # Configure the LLM to use tools
    llm_with_tools = llm.bind_tools(tools)
    
    # Get the LLM response
    response = llm_with_tools.invoke(all_messages)
    
    # Add the response to the messages
    messages.append(response)

    # Check if the response contains a tool call
    if hasattr(response, "tool_calls") and response.tool_calls:
        # Return the tool calls to be executed
        return {"messages": messages, "session_id": state["session_id"], "next": "tools_executor"}
    else:
        # No tool calls, we're done
        return {"messages": messages, "session_id": state["session_id"], "next": END}

# Create the tools executor node
tools = [
    list_available_products,
    get_product_details,
    place_order,
    check_stock
]

tools_executor_node = ToolNode(tools=tools)


def route_tools(state: AgentState):
    """
    Use in the conditional_edge to route to the ToolNode if the last message
    has tool calls. Otherwise, route to the end.
    """
    if isinstance(state, list):
        ai_message = state[-1]
    elif messages := state.get("messages", []):
        ai_message = messages[-1]
    else:
        raise ValueError(f"No messages found in input state to tool_edge: {state}")
    if hasattr(ai_message, "tool_calls") and len(ai_message.tool_calls) > 0:
        return "tools_executor"
    return END


# Create the graph
def create_graph():
    # Define the workflow graph
    workflow = StateGraph(AgentState)
    
    # Add the nodes
    workflow.add_node("assistant", assistant_node)
    workflow.add_node("tools_executor", tools_executor_node)
    
    # Add the edges
    workflow.add_conditional_edges(
        "assistant",
        route_tools,
        {"tools_executor", END},
    )    
    workflow.add_edge("tools_executor", "assistant")
    
    # Set the entry point
    workflow.set_entry_point("assistant")

    memory = MemorySaver()
    # Compile the workflow
    return workflow.compile(checkpointer=memory)

inventory_agent = create_graph()
