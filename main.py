from collections import defaultdict
from pprint import pprint
from typing import List, Tuple, Dict, Set


class OrderManager:
    """Manage customer orders and provide analysis utilities."""

    def __init__(self, orders: List[Tuple[str, str, float, str]] = None):
        # Core data
        self.orders: List[Tuple[str, str, float, str]] = orders[:] if orders else []
        self.customer_names: List[str] = []
        self.orders_by_customer: defaultdict = defaultdict(list)

        # Product/category related structures
        self.classify_product: defaultdict = defaultdict(set)
        self.product_to_category: Dict[str, str] = {}
        self.categories: Set[str] = set()

        # build initial indexes
        self.build_indexes()

    def build_indexes(self) -> None:
        """Build indexes from the `orders` list."""
        self.customer_names.clear()
        self.orders_by_customer.clear()
        self.classify_product.clear()
        self.product_to_category.clear()
        self.categories.clear()

        for name, product, price, category in self.orders:
            if name not in self.customer_names:
                self.customer_names.append(name)
            self.orders_by_customer[name].append((product, price, category))

            # populate product/category mappings
            self.classify_product[category].add(product)
            self.product_to_category[product] = category
            self.categories.add(category)

    def add_order(self, name: str, product: str, price: float, category: str) -> None:
        """Add an order and update indexes."""
        self.orders.append((name, product, float(price), category))
        if name not in self.customer_names:
            self.customer_names.append(name)
        self.orders_by_customer[name].append((product, float(price), category))

        # update product/category indexes
        self.classify_product[category].add(product)
        self.product_to_category[product] = category
        self.categories.add(category)

    def list_customer_names(self) -> List[str]:
        return list(self.customer_names)

    def get_orders_for_customer(self, name: str) -> List[Tuple[str, float, str]]:
        return list(self.orders_by_customer.get(name, []))

    def classify_products_by_category(self) -> Dict[str, List[str]]:
        return {k: list(v) for k, v in self.classify_product.items()}

    def get_category_for_product(self, product: str):
        return self.product_to_category.get(product)

    def list_categories(self) -> Set[str]:
        return set(self.categories)

    def classify_customers_by_value(self) -> Dict[str, str]:
        """Classify customers by total spent: high (>100), moderate (50-100), low (<50)."""
        customer_value_classification: Dict[str, str] = {}
        for customer in self.customer_names:
            total_spent = sum(price for _, price, _ in self.orders_by_customer[customer])
            if total_spent > 100:
                customer_value_classification[customer] = 'high-value buyer'
            elif 50 <= total_spent <= 100:
                customer_value_classification[customer] = 'moderate buyer'
            else:
                customer_value_classification[customer] = 'low-value buyer'
        return customer_value_classification

    def analyze_orders(self) -> Dict[str, object]:
        # Total revenue per product category
        revenue_per_category = defaultdict(float)
        for _, _, price, category in self.orders:
            revenue_per_category[category] += price

        # Unique products
        unique_products = set(product for _, product, _, _ in self.orders)

        # Customers who purchased electronics
        electronics_customers = [
            customer
            for customer in self.customer_names
            if any(category == 'Electronics' for _, _, category in self.orders_by_customer[customer])
        ]

        # Top three highest-spending customers
        customer_spending = {
            customer: sum(price for _, price, _ in self.orders_by_customer[customer])
            for customer in self.customer_names
        }
        top_three_customers = sorted(customer_spending.items(), key=lambda x: x[1], reverse=True)[:3]

        return {
            'revenue_per_category': dict(revenue_per_category),
            'unique_products': unique_products,
            'electronics_customers': electronics_customers,
            'top_three_customers': top_three_customers,
        }

    def additional_analysis(self) -> Dict[str, object]:
        customer_spending_summary = {}
        category_customers = defaultdict(set)

        for customer in self.customer_names:
            total_spent = sum(price for _, price, _ in self.orders_by_customer[customer])
            classification = self.classify_customers_by_value()[customer]
            customer_spending_summary[customer] = {
                'total_spent': total_spent,
                'classification': classification,
            }
            for _, _, category in self.orders_by_customer[customer]:
                category_customers[category].add(customer)

        # Customers who purchased from multiple categories
        multi_category_customers = {
            customer
            for customer in self.customer_names
            if sum(1 for category in category_customers if customer in category_customers[category]) > 1
        }

        # Common customers who bought both electronics and apparel
        electronics_customers = category_customers['Electronics']
        apparel_customers = category_customers['Apparel']
        common_customers = electronics_customers.intersection(apparel_customers)

        return {
            'customer_spending_summary': customer_spending_summary,
            'multi_category_customers': multi_category_customers,
            'common_electronics_apparel_customers': common_customers,
        }

    def print_summary(self) -> None:
        print("Customer names:")
        pprint(self.list_customer_names())
        print("\nAll orders (tuples):")
        pprint(self.orders)
        print("\nOrders grouped by customer:")
        pprint({k: v for k, v in self.orders_by_customer.items()})


if __name__ == "__main__":
    # sample orders
    sample_orders = [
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

    manager = OrderManager(sample_orders)

    print("Initial data:")
    manager.print_summary()

    # add a new order
    print('\nAdding a new order for Bob...')
    manager.add_order('Bob', 'Espresso Machine', 249.99, 'Home')

    print('\nAfter adding order:')
    manager.print_summary()

    print('\nProducts classified by category:')
    pprint(manager.classify_products_by_category())

    print('\nProduct -> Category mapping:')
    pprint(manager.product_to_category)

    print('\nUnique product categories:')
    pprint(manager.list_categories())

    print('\nCustomer value classification:')
    pprint(manager.classify_customers_by_value())

    print('\nOrder analysis:')
    pprint(manager.analyze_orders())

    print('\nAdditional analysis:')
    pprint(manager.additional_analysis())
 