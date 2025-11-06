from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv

location = os.getenv("LOCATION")
project_name = os.getenv("PROJECT_NAME")

client = genai.Client(
    vertexai={
        "project": project_name,
        "location": location
    }
)
database = [
        {
            "product": 
                "Laptop", 
                    "availability": "unavailable", 
                    "price": 90000,
                    "category":"Electronic"
                    },
        {
            "product": 
                "Phone", 
                    "availability": "available", 
                    "price": 40000,
                    "category":"Electronic"
        },
        {
            "product": 
                "Smart Watch", 
                    "availability": "available", 
                    "price": 40000,
                    "category":"Electronic"
        },
        {
            "product": 
                "Pizza", 
                    "availability": "available", 
                    "price": 700,
                    "category": "Food"
                    
        },
        {
            "product": 
                "Burger", 
                    "availability": "unavailable", 
                    "price": 100,
                    "category":"Food"
        },
        {
            "product": 
                "Noodles", 
                    "availability": "available", 
                    "price": 300,
                    "category": "Food"
                    },
            {
                "product":
                    "Paneer",
                        "availability": "available",
                        "price": 230,
                        "category": "Food"
        }
    ]
get_product = {
    "name": "get_product",
    "description": "Checks if the product is available in the database.",
    "parameters": 
        {
            "type": "object",
            "properties": 
                {
                    "product": 
                    {   
                        "type": "string", 
                        "description": "Name of the product"
                    },
                },
        "required": ["product"],
    },
}
def get_product_func(product):
    for item in database:
        if item["product"] == product:
            return {"availability": item["availability"]}
    return {"availability": "not found"}
def get_price_func(product):
    for item in database:
        if item["product"] == product:
            return {"price": f"Rs {item['price']}"}
    return {"price": "not found"}
tools = types.Tool(function_declarations=[
    types.FunctionDeclaration(**get_product),
])
config = types.GenerateContentConfig(tools=[tools])
contents = [
    types.Content(role="user", parts=[types.Part(text="Check if Smart Watch is available, and if yes, tell me its price.")])
]
response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents=contents,
    config=config,
)
tool_call = response.candidates[0].content.parts[0].function_call
if tool_call and tool_call.name == "get_product":
    print(f"Function called by Gemini: get_product_func")
    product_result = get_product_func(**tool_call.args)
    print("Availability:", product_result)
    if product_result["availability"] == "available":
        print("Status: Product is available")
        print(f"Function called by Gemini: get_price_func")
        price_call = get_price_func(**tool_call.args)
        combined_result = {
            "availability": product_result["availability"],
            "price": price_call["price"]
        }
        function_response_part = [
            types.Part.from_function_response(
                name="get_product",
                response={"result": product_result},
            ),
            types.Part.from_function_response(
                name="get_price",
                response={"result": price_call},
            )
        ]
        contents.append(response.candidates[0].content)
        contents.append(types.Content(role="user", parts=function_response_part))
        final_response = client.models.generate_content(
            model="gemini-2.0-flash",
            config=config,
            contents=contents,
        )
        print("Final Answer:", final_response.text)
    else:
        print("get_price_func is not called ")
        print("Status: Product unavailable")