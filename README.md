# Smart Inventory Chatbot

A WhatsApp-based intelligent inventory management chatbot built with Flask, LangChain, and Twilio. This application allows users to interact with an inventory system through WhatsApp messages, enabling them to check product availability, get product details, and place orders using natural language.

## Features

- 🤖 **AI-Powered Conversations**: Uses OpenAI GPT-4o-mini for natural language understanding
- 📱 **WhatsApp Integration**: Seamless communication through Twilio WhatsApp API
- 📦 **Inventory Management**: Real-time product listing, stock checking, and order placement
- 🗄️ **Database Integration**: PostgreSQL database for persistent inventory storage
- 🔄 **Session Management**: Maintains conversation context for each user
- 🛠️ **Tool-Based Architecture**: Modular design with LangChain tools for different operations

## Architecture

The application uses a modern AI agent architecture:

- **Flask API**: Handles webhook requests from Twilio
- **LangGraph Agent**: Orchestrates conversation flow and tool usage
- **LangChain Tools**: Modular functions for inventory operations
- **PostgreSQL Database**: Stores product information
- **Twilio WhatsApp API**: Enables WhatsApp messaging

## Available Operations

The chatbot can handle the following inventory operations:

1. **List Products**: Show all available products with quantities
2. **Product Details**: Get specific information about a product
3. **Check Stock**: Verify availability of specific items
4. **Place Orders**: Process orders and update inventory

## Prerequisites

- Python 3.8+
- PostgreSQL database
- Twilio account with WhatsApp sandbox or approved WhatsApp Business API
- OpenAI API key

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/EzzEddin/smart-inventory-chatbot
   cd smart_inventory_chatbot
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the project root with the following variables:
   ```env
   # Twilio Configuration
   TWILIO_ACCOUNT_SID=your_twilio_account_sid
   TWILIO_AUTH_TOKEN=your_twilio_auth_token
   TWILIO_PHONE_NUMBER=your_twilio_whatsapp_number
   MY_PHONE_NUMBER=your_personal_phone_number

   # OpenAI Configuration
   OPENAI_API_KEY=your_openai_api_key

   # Database Configuration
   DB_USERNAME=your_db_username
   DB_PASSWORD=your_db_password
   DB_HOST=your_db_host
   DB_PORT=your_db_port
   DB_NAME=your_db_name
   ```

5. **Set up the database**:
   - Create a PostgreSQL database
   - Run the application once to create tables automatically
   - Optionally, run the sample data insertion:
     ```bash
     python insert_db.py
     ```

## Configuration

### Twilio Setup

1. Create a Twilio account at [twilio.com](https://www.twilio.com)
2. Set up WhatsApp sandbox or get WhatsApp Business API approval
3. Configure webhook URL to point to your application's `/message` endpoint
4. Note down your Account SID, Auth Token, and WhatsApp phone number

### OpenAI Setup

1. Create an OpenAI account at [openai.com](https://openai.com)
2. Generate an API key from the dashboard
3. Add the API key to your `.env` file

### Database Setup

1. Install and configure PostgreSQL
2. Create a database for the application
3. Update the database connection details in your `.env` file

## Usage

1. **Start the application**:
   ```bash
   python main.py
   ```
   The server will start on `http://localhost:8000`

2. **Test the API**:
   Visit `http://localhost:8000` to see the welcome message

3. **Use WhatsApp**:
   - Send messages to your Twilio WhatsApp number
   - Try commands like:
     - "What products do you have?"
     - "Tell me about the smartwatch"
     - "Is the umbrella in stock?"
     - "I want to order a smartwatch"

## API Endpoints

### `GET /`
Returns a welcome message and API status.

**Response**:
```json
{
  "status": "success",
  "message": "Welcome to Smart Inventory Chatbot API"
}
```

### `POST /message`
Webhook endpoint for Twilio WhatsApp messages.

**Parameters**:
- `Body`: The message content from WhatsApp
- `From`: The sender's phone number

**Response**:
```json
{
  "status": "success",
  "message": "Response message"
}
```

## Project Structure

```
smart_inventory_chatbot/
├── .env                    # Environment variables (not in repo)
├── .gitignore             # Git ignore rules
├── README.md              # Project documentation
├── requirements.txt       # Python dependencies
├── main.py               # Flask application and webhook handler
├── agent.py              # LangGraph agent configuration
├── models.py             # SQLAlchemy database models
├── tools.py              # LangChain tools for inventory operations
└── insert_db.py          # Sample data insertion script
```

## Key Components

### Agent (`agent.py`)
- Configures the LangGraph agent with OpenAI GPT-4o-mini
- Defines conversation flow and tool routing
- Manages session state and memory

### Tools (`tools.py`)
- `list_available_products()`: Lists all products with quantities
- `get_product_details(product_name)`: Gets specific product information
- `place_order(product_name)`: Processes orders and updates inventory
- `check_stock(product_name)`: Checks product availability

### Models (`models.py`)
- Defines the `Product` database model
- Configures PostgreSQL connection
- Handles database session management

### Main Application (`main.py`)
- Flask web server setup
- Twilio webhook handling
- Message processing and response generation

## Sample Interactions

**User**: "What products do you have?"
**Bot**: "Here are the available products in our inventory:
1. Collapsible Umbrella - 2 in stock
2. Hybrid Smartwatch - 1 in stock"

**User**: "Tell me about the smartwatch"
**Bot**: "Here are the details for the Hybrid Smartwatch:
- Product ID: 2
- Name: Hybrid Smartwatch
- Available quantity: 1"

**User**: "I want to order a smartwatch"
**Bot**: "Great! I've successfully placed your order for Hybrid Smartwatch. Order details:
- Order ID: [unique-id]
- Product: Hybrid Smartwatch
- Status: Confirmed
- Remaining stock: 0"

## Security Considerations

- Environment variables are used for sensitive configuration
- Database credentials are not hardcoded
- API keys are stored securely in `.env` file
- Input validation is handled by LangChain tools
- Error handling prevents information leakage

## Troubleshooting

### Common Issues

1. **Database Connection Error**:
   - Verify PostgreSQL is running
   - Check database credentials in `.env`
   - Ensure database exists

2. **Twilio Webhook Issues**:
   - Verify webhook URL is publicly accessible
   - Check Twilio credentials
   - Ensure WhatsApp sandbox is properly configured

3. **OpenAI API Errors**:
   - Verify API key is valid
   - Check API usage limits
   - Ensure sufficient credits

### Debugging

- Check application logs for detailed error messages
- Use Twilio's webhook debugger for webhook issues
- Test individual components separately

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review Twilio and OpenAI documentation

## Future Enhancements

- Add user authentication
- Implement order history tracking
- Add product categories and search
- Support for multiple languages
- Integration with external inventory systems
- Analytics and reporting features