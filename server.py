from flask import Flask, request

app = Flask(__name__)

#home page endpoint
@app.route("/", methods=["GET"])
def hello_world():
    return "<h1>Hello World, CH59! Welcome to our server.</h1>"

#http://127.0.0.1:5000/cohort59
@app.route("/cohort59") 
def hi():
    return "<h1>Hello Cohort#59.</h1>"

#http://127.0.0.1:5000/home
@app.get("/home")
def home():
    print("Home endpoint accessed")
    return "Welcome to the home page!"

#http://127.0.0.1:5000/about
@app.get("/about")
def about():
    print("about endpoint accessed")
    return "Welcome to the about page!"

#API (Application Programing  Interface) and list - get request and return response

#http://127.0.0.1:5000/api/students
@app.get("/api/students")
def students():
    print ("Student endpoint accessed")
    student_names=["Brittany, Tatiana, Alexaner, James, Ray, Britney, David, Maryna"]
    return student_names

#path parameter / dynamic route
@app.get("/greet/<name>") #string, int or float can be used here. Default is string.
def greet(name):
    return f"Hello {name}"

#http://127.0.0.1:5000/contact
@app.get("/contact")
def contact_api():
    print ("Contact API endpoint accessed")
    user = {"name": "James", "age": 45} #dictionary can be used also. Key value pair.
    return user
#"leo" str type:string
#20 int type:int
#1.234 float type:float


#assignment #1 -----------------------------------------------------------

products = [
            {"title":"Wireless Mouse", "price" :"$40.00","category": "electronics"},
            {"title":"Wireless Keyboard", "price":"$50.00", "category": "electronics"},
            {"title":"HDMI Cable", "price":"$10.00", "category": "cables"}
            ]

#http://127.0.0.1:5000/products
@app.get("/products")
def product_api():
    print ("Product API endpoint accessed")
    #product_count=len(products) 
    return products
    #return f"Products:{products} <br> Products Count:{product_count}"

@app.post("/products")
def add_product():
    data=request.json   #get the data from the request body
    products.append(data) #add the data to the list
    return "Product added successfully"   

@app.get("/products/count")
def product_count():
    print ("Product count API endpoint accessed")
    products = {"Wireless Mouse": "$40.00", "Wireless Keyboard": "$50.00"}
    product_count=len(products) 
    return f"Number of products: {product_count}" 



#assignment #2-----------------------------------------------------------

coupons=[
    {"name": "save10", "discount": 0.10},
    {"name": "save50", "discount": 0.50},
    ]
#add endpoints
@app.get("/coupons")
def get_coupons():
    print("Coupons API endpoint accessed")
    return coupons

@app.post("/coupons")
def add_coupon():
    data=request.json   #get the data from the request body
    coupons.append(data) #add the data to the list
    return "Coupon added successfully", 201 #201 means created successfully

@app.get("/coupons/name/<string:name>")
def coupon_name(name):
    print ("Coupon by name API endpoint accessed")
    filtered_coupons = [coupon for coupon in coupons if coupon["name"] == name] #list comprehension
    if filtered_coupons:
        return {"coupons": filtered_coupons}
    else:
        return f"Sorry, we don't have a coupon with the title {name}.", 404 #404 means not found



#assignment #3 ------------------------------------------------------------

# /products/category/<string:category>  to get product by category
@app.get("/products/category/<string:category>")
def product_category(category):
    print ("Product by category API endpoint accessed")
    filtered_products = [product for product in products if product["category"] == category]
    if filtered_products:
        return {"products": filtered_products}
    else:
        return f"Sorry, we don't have products in the {category} category"

#/products/price/<string:price>   to get product by price
@app.get("/products/price/<string:price>")
def product_price(price):
    print ("Product by price API endpoint accessed")
    filtered_products = [product for product in products if product["price"] == price]
    if filtered_products:
        return {"products": filtered_products}
    else:
        return f"Sorry, we don't have products with the price {price}."

#/products/title/<string:title>  to get product by title  
@app.get("/products/title/<string:title>")
def product_title(title):
    print ("Product by title API endpoint accessed")
    filtered_products = [product for product in products if product["title"] == title]
    if filtered_products:
        return {"products": filtered_products}
    else:
        return f"Sorry, we don't have a product with the title {title}."

@app.get("/api/reports/total")   #to get total value of catelog
def total_value():
    print ("Total value API endpoint accessed")
    total = 0
    for product in products:
        price = float(product["price"].strip("$"))
        total += price
    return f"Total value of the catalog: ${total:.2f}"
    
#Students API with GET and POST methods-----------------------------------------

students=[
    {"id":1, "name": "Bruce", "age":54, "email": "bruce@gmail.com"},
    {"id":2, "name": "Clark", "age":49, "email": "clark@gmail.com"},
    {"id":3, "name": "Diana", "age":30, "email": "diana@gmail.com"},
    {"id":4, "name": "Barry", "age":28, "email": "barry@gmail.com"},
    ]

@app.get("/students")
def get_students():
    return students

@app.post("/students")
def add_student():
    data=request.json   #get the data from the request body
    students.append(data) #add the data to the list
    return "Student added successfully"

#final report ----------------------------------------------------------------##### 
products_list = [
  {"id": 1, "title": "Laptop", "category": "Electronics", "price": 899.99},
  {"id": 2, "title": "Headphones", "category": "Electronics", "price": 199.99},
  {"id": 3, "title": "Coffee Mug", "category": "Kitchen", "price": 12.50},
  {"id": 4, "title": "Notebook", "category": "Stationery", "price": 5.99}
]
@app.get("/products_list")
def get_all_products():
    return products_list

#post to products_list
@app.post("/products_list")
def save_product():
    data=request.json   #get the data from the request body
    products_list.append(data) #add the data to the list
    return "Product list updated successfully"

#get from products_list by category
@app.get("/products_list/category/<string:category>")
def product_list_category(category):
    print ("Product by category API endpoint accessed")
    filtered_products_list = [product for product in products_list if product["category"] == category]
    if filtered_products_list:
        return {"products_list": filtered_products_list}
    else:
        return f"Sorry, we don't have products in the {category} category"
    
#to get products with a price lower than the specified amount
@app.get("/products_list/price/<price>")   
def products_below_price(price):
    print ("Products below price API endpoint accessed")
    try:
        price = float(price)
    except ValueError:
        return "Invalid price format. Please provide a numeric value.", 400

    filtered_products_list = [product for product in products_list if float(product["price"]) < price]
    if filtered_products_list:
        return {"products_list": filtered_products_list}
    else:
        return f"Sorry, we don't have products below the price ${price:.2f}."
    
#get from products_list by title/name
@app.get("/products_list/search/<string:title>")
def product_list_title(title):
    print ("Product list by title API endpoint accessed")
    filtered_products_list = [product for product in products_list if product["title"] == title]
    if filtered_products_list:
        return {"products_list": filtered_products_list}
    else:
        return f"Sorry, we don't have a product with the name {title}."


app.run(debug=True)

#app.run(debug=True, port=5001) #to run on different port