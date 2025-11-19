from collections import defaultdict
from pprint import pprint

classify_product = defaultdict(set)

# Map each product -> category
product_to_category = {}

# Set of unique categories
categories = set()

# List of customer names
customer_names = []

# Each order is stored as a tuple: (customer_name, product, price, category)
orders = [
	("Alice", "Laptop", 1200.00, "Electronics"),
	("Bob", "Coffee Maker", 80.50, "Home"),
	("Alice", "Mouse", 25.00, "Electronics"),
	("Carol", "T-shirt", 19.99, "Apparel"),
	("Avijit", "T-shirt", 9.99, "Apparel"),
	("Avijit", "Kayboard", 25.00, "Electronics"),
	("David", "Headphones", 45.00, "Electronics"),
	("Eve", "Blender", 60.00, "Home"),
	("Frank", "Jeans", 40.00, "Apparel"),
	("Grace", "Smartphone", 699.99, "Electronics"),
	("Heidi", "Dress", 89.99, "Apparel"),
	("Ivan", "Microwave", 120.00, "Home"),
	("Judy", "Tablet", 329.99, "Electronics"),
	("Judy", "Microwave", 120.00, "Home"),
]

# Dictionary mapping customer name -> list of ordered products (product, price, category)
orders_by_customer = defaultdict(list)

def _build_indexes():
	"""Build customer_names and orders_by_customer from `orders` list."""
	customer_names.clear()
	orders_by_customer.clear()
	# clear product/category indexes
	classify_product.clear()
	product_to_category.clear()
	categories.clear()

	for name, product, price, category in orders:
		if name not in customer_names:
			customer_names.append(name)
		orders_by_customer[name].append((product, price, category))
		# populate product/category mappings
		classify_product[category].add(product)
		product_to_category[product] = category
		categories.add(category)


def add_order(name: str, product: str, price: float, category: str):
	"""Add an order and update indexes."""
	orders.append((name, product, float(price), category))
	if name not in customer_names:
		customer_names.append(name)
	orders_by_customer[name].append((product, float(price), category))
	# update product/category indexes for the new order
	classify_product[category].add(product)
	product_to_category[product] = category
	categories.add(category)


def list_customer_names():
	return list(customer_names)


def get_orders_for_customer(name: str):
	return list(orders_by_customer.get(name, []))


def print_summary():
	print("Customer names:")
	pprint(list_customer_names())
	print("\nAll orders (tuples):")
	pprint(orders)
	print("\nOrders grouped by customer:")
	pprint({k: v for k, v in orders_by_customer.items()})
	
def classify_products_by_category():
    classify_product.clear()
    for _, product, _, category in orders:
        classify_product[category].add(product)
    return {k: list(v) for k, v in classify_product.items()}


def get_category_for_product(product: str):
	return product_to_category.get(product)


def list_categories():
	return set(categories)

'''
• Use a loop to calculate the total amount each customer spends
• If the total purchase value is above $100, classify the customer as a high-value buyer
• If it is between $50 and $100, classify the customer as a moderate buyer
• If it is below $50, classify them as a low-value buyer
'''
def classify_customers_by_value():
    customer_value_classification = {}
    for customer in customer_names:
        total_spent = sum(price for _, price, _ in orders_by_customer[customer])
        if total_spent > 100:
            customer_value_classification[customer] = 'high-value buyer'
        elif 50 <= total_spent <= 100:
            customer_value_classification[customer] = 'moderate buyer'
        else:
            customer_value_classification[customer] = 'low-value buyer'
    return customer_value_classification

'''
• Calculate the total revenue per product category and store it in a dictionary
• Extract unique products from all orders using a set
• Use a list comprehension to find all customers who purchased electronics
• Identify the top three highest-spending customers using sorting
'''

def analyze_orders():
    # Total revenue per product category
    revenue_per_category = defaultdict(float)
    for _, _, price, category in orders:
        revenue_per_category[category] += price

    # Unique products
    unique_products = set(product for _, product, _, _ in orders)

    # Customers who purchased electronics
    electronics_customers = [customer for customer in customer_names if any(category == 'Electronics' for _, _, category in orders_by_customer[customer])]

    # Top three highest-spending customers
    customer_spending = {customer: sum(price for _, price, _ in orders_by_customer[customer]) for customer in customer_names}
    top_three_customers = sorted(customer_spending.items(), key=lambda x: x[1], reverse=True)[:3]

    return {
        'revenue_per_category': dict(revenue_per_category),
        'unique_products': unique_products,
        'electronics_customers': electronics_customers,
        'top_three_customers': top_three_customers
    }


'''
• Print a summary of each customer’s total spending and their classification
• Use set operations to find customers who purchased from multiple categories
• Identify common customers who bought both electronics and clothing
'''
def additional_analysis():
	customer_spending_summary = {}
	category_customers = defaultdict(set)

	for customer in customer_names:
		total_spent = sum(price for _, price, _ in orders_by_customer[customer])
		classification = classify_customers_by_value()[customer]
		customer_spending_summary[customer] = {
			'total_spent': total_spent,
			'classification': classification
		}
		for _, _, category in orders_by_customer[customer]:
			category_customers[category].add(customer)

	# Customers who purchased from multiple categories
	multi_category_customers = {customer for customer in customer_names if sum(1 for category in category_customers if customer in category_customers[category]) > 1}

	# Common customers who bought both electronics and clothing (apparel)
	electronics_customers = category_customers['Electronics']
	apparel_customers = category_customers['Apparel']
	common_customers = electronics_customers.intersection(apparel_customers)

	return {
		'customer_spending_summary': customer_spending_summary,
		'multi_category_customers': multi_category_customers,
		'common_electronics_apparel_customers': common_customers
	}

if __name__ == "__main__":
	# initial build
	_build_indexes()

	print("Initial data:")
	print_summary()

	# add a new order
	print('\nAdding a new order for Bob...')
	add_order('Bob', 'Espresso Machine', 249.99, 'Home')

	print('\nAfter adding order:')
	print_summary()
	print('\nProducts classified by category:')
	print(classify_products_by_category())

	print('\nProduct -> Category mapping:')
	pprint(product_to_category)

	print('\nUnique product categories:')
	pprint(list_categories())
	print('\nCustomer value classification:')
	pprint(classify_customers_by_value())
	print('\nOrder analysis:')
	pprint(analyze_orders())

	pprint('\nAdditional analysis:')
	pprint(additional_analysis())


	