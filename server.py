from flask import Flask

app = Flask(__name__)

#home page endpoint

@app.route("/", methods=["GET"])
def hello_world():
    return "<h1>Hello World, CH59!</h1>"

@app.route("/cohort59") 
def hi():
    return "<h1>Hello Cohort#59</h1>"

@app.get("/home")
def home():
    print("Home endpoint accessed")
    return "Welcome to the home page!"

@app.get("/about")
def about():
    print("about endpoint accessed")
    return "Welcome to the about page!"

#API and list

@app.get("/api/students")
def students():
    print ("Student endpoint accessed")
    student_names=["Brittany, Tatiana, Alexaner, James, Ray, Britney, David, Maryna"]
    return student_names

#path parameter / dynamic route

@app.get("/greet/<name>") #string, int or float can be used here. Default is string.
def greet(name):
    return f"Hello {name}"

@app.get("/contact")
def contact_api():
    print ("Contact API endpoint accessed")
    user = {"name": "James", "age": 45} #dictionary can be used also. Key value pair.
    return user
#"leo" str type:string
#20 int type:int
#1.234 float type:float

@app.get("/products")
def product_api():
    print ("Product API endpoint accessed")
    products = {"Wireless Mouse": "$40.00", "Wireless Keyboard": "$50.00"}
    #product_count=len(products) 
    return products
    #return f"Products:{products} <br> Products Count:{product_count}"
    
@app.get("/products/count")
def product_count():
    print ("Product count API endpoint accessed")
    products = {"Wireless Mouse": "$40.00", "Wireless Keyboard": "$50.00"}
    product_count=len(products) 
    return f"Number of products: {product_count}" 

app.run(debug=True)

#