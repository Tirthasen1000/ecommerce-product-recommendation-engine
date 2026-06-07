import heapq
import pandas as pd
from collections import defaultdict


# ==================================================
# Product Class
# ==================================================

class Product:
    def __init__(self, product_id, name, category, rating):
        self.product_id = int(product_id)
        self.name = name
        self.category = category
        self.rating = float(rating)

    def __str__(self):
        return f"{self.product_id} | {self.name} | {self.category} | Rating: {self.rating}"


# ==================================================
# User Class
# ==================================================

class User:
    def __init__(self, user_id, name):
        self.user_id = int(user_id)
        self.name = name
        self.purchase_history = []
        self.search_history = []
        self.cart_items = []

    def add_purchase(self, product_id):
        self.purchase_history.append(int(product_id))

    def add_search(self, keyword):
        self.search_history.append(keyword)

    def add_cart_item(self, product_id):
        self.cart_items.append(int(product_id))


# ==================================================
# Recommendation Engine
# ==================================================

class RecommendationEngine:

    def __init__(self):
        self.products = {}
        self.users = {}

    def add_product(self, product):
        self.products[product.product_id] = product

    def add_user(self, user):
        self.users[user.user_id] = user

    def display_products(self):

        print("\nAVAILABLE PRODUCTS")
        print("-" * 60)

        for product in self.products.values():
            print(product)

    # ------------------------------------------------
    # Similarity Score Calculation
    # ------------------------------------------------

    def calculate_scores(self, user_id):

        user = self.users[user_id]

        scores = defaultdict(float)

        purchased_categories = set()

        for pid in user.purchase_history:

            if pid in self.products:
                purchased_categories.add(
                    self.products[pid].category
                )

        for product in self.products.values():

            if product.product_id in user.purchase_history:
                continue

            score = 0

            # Category Match
            if product.category in purchased_categories:
                score += 50

            # Rating Weight
            score += product.rating * 10

            # Search Match
            for keyword in user.search_history:

                if keyword.lower() in product.name.lower():
                    score += 30

            # Cart Match
            for cart_pid in user.cart_items:

                if cart_pid in self.products:

                    cart_product = self.products[cart_pid]

                    if cart_product.category == product.category:
                        score += 20

            scores[product.product_id] = score

        return scores

    # ------------------------------------------------
    # Top Recommendations
    # ------------------------------------------------

    def get_top_recommendations(self, user_id, top_n=5):

        scores = self.calculate_scores(user_id)

        heap = []

        for pid, score in scores.items():
            heapq.heappush(heap, (-score, pid))

        recommendations = []

        for _ in range(min(top_n, len(heap))):

            score, pid = heapq.heappop(heap)

            recommendations.append(
                (self.products[pid], -score)
            )

        return recommendations

    # ------------------------------------------------
    # Similar Products
    # ------------------------------------------------

    def similar_products(self, product_id):

        if product_id not in self.products:
            return []

        target = self.products[product_id]

        result = []

        for product in self.products.values():

            if product.product_id == product_id:
                continue

            if product.category == target.category:
                result.append(product)

        result.sort(
            key=lambda x: x.rating,
            reverse=True
        )

        return result

    # ------------------------------------------------
    # Category Recommendations
    # ------------------------------------------------

    def category_recommendations(self, category):

        result = []

        for product in self.products.values():

            if product.category.lower() == category.lower():
                result.append(product)

        result.sort(
            key=lambda x: x.rating,
            reverse=True
        )

        return result

    # ------------------------------------------------
    # Report Generation
    # ------------------------------------------------

    def generate_report(self, user_id):

        recommendations = self.get_top_recommendations(
            user_id,
            top_n=5
        )

        with open(
                "outputs/recommendation_report.txt",
                "w",
                encoding="utf-8"
        ) as file:

            file.write(
                "E-COMMERCE PRODUCT RECOMMENDATION REPORT\n"
            )

            file.write("=" * 50 + "\n\n")

            for product, score in recommendations:

                file.write(
                    f"{product.name} "
                    f"(Score: {score})\n"
                )

        print(
            "\nReport saved in outputs/recommendation_report.txt"
        )


# ==================================================
# Load Products CSV
# ==================================================

def load_products(engine):

    df = pd.read_csv("data/products.csv")

    for _, row in df.iterrows():

        product = Product(
            row["product_id"],
            row["name"],
            row["category"],
            row["rating"]
        )

        engine.add_product(product)


# ==================================================
# Load Users CSV
# ==================================================

def load_users(engine):

    df = pd.read_csv("data/users.csv")

    for _, row in df.iterrows():

        user = User(
            row["user_id"],
            row["name"]
        )

        purchases = str(row["purchases"]).split(";")

        for pid in purchases:

            if pid.strip():
                user.add_purchase(pid)

        searches = str(row["searches"]).split(";")

        for keyword in searches:

            if keyword.strip():
                user.add_search(keyword)

        cart_items = str(row["cart_items"]).split(";")

        for pid in cart_items:

            if pid.strip():
                user.add_cart_item(pid)

        engine.add_user(user)


# ==================================================
# Menu
# ==================================================

def menu():

    engine = RecommendationEngine()

    load_products(engine)
    load_users(engine)

    while True:

        print("\n")
        print("=" * 50)
        print("E-COMMERCE RECOMMENDATION ENGINE")
        print("=" * 50)

        print("1. View Products")
        print("2. Top Recommendations")
        print("3. Similar Products")
        print("4. Category Recommendations")
        print("5. Generate Report")
        print("6. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":

            engine.display_products()

        elif choice == "2":

            user_id = int(
                input("Enter User ID: ")
            )

            recommendations = engine.get_top_recommendations(
                user_id
            )

            print("\nTOP RECOMMENDATIONS")
            print("-" * 50)

            for product, score in recommendations:

                print(
                    f"{product.name} | Score: {score}"
                )

        elif choice == "3":

            pid = int(
                input("Enter Product ID: ")
            )

            products = engine.similar_products(pid)

            print("\nSIMILAR PRODUCTS")
            print("-" * 50)

            for product in products:
                print(product)

        elif choice == "4":

            category = input(
                "Enter Category: "
            )

            result = engine.category_recommendations(
                category
            )

            print("\nCATEGORY PRODUCTS")
            print("-" * 50)

            for product in result:
                print(product)

        elif choice == "5":

            user_id = int(
                input("Enter User ID: ")
            )

            engine.generate_report(user_id)

        elif choice == "6":

            print("\nThank You!")
            break

        else:

            print("\nInvalid Choice")


# ==================================================
# Driver
# ==================================================

if __name__ == "__main__":
    menu()