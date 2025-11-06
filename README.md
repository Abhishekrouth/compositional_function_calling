# Compositional function calling

This is an example of Compositional function calling, where the 2nd function is called only when 
the query satisfy the 1st function. If a Product is available in the database then only 2nd funtion 
will executes and will show price of the product.

## Features:

* database : contains the details of the products such as product name, availability and price.
* get_price: Schema of price of the product
* def get_product_func: Local function to execute the details of the product
* def get_price_func: Local function to execute the price details of the product

## Technologies used:

1. google.genai
2. vertexai
3. Gemini function calling feature

### Sample outputs:

* When product is available:

        Input: Check if Smart watch is available, and if yes, tell me its price.

        Reponse:Function called by Gemini: get_product_func
        Availability: {'availability': 'available'}
        Status: Product is available
        Function called by Gemini: get_price_func
        Final Answer: Smart Watch is available and its price is Rs 40000.


* When the product is unavailable:

        Input: Check if Laptop is available, and if yes, tell me its price.

        Response:Function called by Gemini: get_product_func
        Availability: {'availability': 'unavailable'}
        get_price_func is not called
        Status: Product unavailable