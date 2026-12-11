class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = int(building_number)
    def get_full_address(self):
        return str(self.building_number) + " " + self.street + ", " + self.city
class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.__description = "Shipment"
        self.__weight = 1.0
        self.__delivery_fee = 1.0
        self.__destination = destination
        self.set_description(description)
        self.set_weight(weight)
        self.set_delivery_fee(delivery_fee)
    def get_tracking_code(self):
        return self.__tracking_code
    def get_description(self):
        return self.__description
    def set_description(self, value):
        if value != "" and value is not None:
            self.__description = value
    def get_weight(self):
        return self.__weight
    def set_weight(self, value):
        if float(value) > 0:
            self.__weight = float(value)
    def get_delivery_fee(self):
        return self.__delivery_fee
    def set_delivery_fee(self, value):
        if float(value) > 0:
            self.__delivery_fee = float(value)
    def update_delivery_fee(self, new_fee):
        if float(new_fee) > 0:
            self.__delivery_fee = float(new_fee)
    def get_destination(self):
        return self.__destination
    def set_destination(self, address):
        self.__destination = address
    def get_estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)
    def print_shipment(self):
        print("Tracking Code:", self.__tracking_code)
        print("Description:", self.__description)
        print("Weight:", self.__weight, "KG")
        print("Delivery Fee:", self.__delivery_fee, "EGP")
        print("Address:", self.__destination.get_full_address())
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")
class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
    def print_shipment(self):
        print("Standard Shipment")
        super().print_shipment()
class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.__extra_fee = 0.0
        self.set_extra_fee(extra_fee)
    def get_extra_fee(self):
        return self.__extra_fee
    def set_extra_fee(self, value):
        if float(value) >= 0:
            self.__extra_fee = float(value)
    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5) + self.__extra_fee
    def print_shipment(self):
        print("Express Shipment")
        print("Tracking Code:", self.get_tracking_code())
        print("Description:", self.get_description())
        print("Weight:", self.get_weight(), "KG")
        print("Delivery Fee:", self.get_delivery_fee(), "EGP")
        print("Extra Fee:", self.__extra_fee, "EGP")
        print("Address:", self.get_destination().get_full_address())
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")
class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.__destination_country = "Unknown"
        self.__customs_fee = 0.0
        self.set_destination_country(destination_country)
        self.set_customs_fee(customs_fee)
    def get_destination_country(self):
        return self.__destination_country
    def set_destination_country(self, value):
        if value != "" and value is not None:
            self.__destination_country = value
    def get_customs_fee(self):
        return self.__customs_fee
    def set_customs_fee(self, value):
        if float(value) >= 0:
            self.__customs_fee = float(value)
    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5) + self.__customs_fee
    def print_shipment(self):
        print("International Shipment")
        print("Tracking Code:", self.get_tracking_code())
        print("Description:", self.get_description())
        print("Weight:", self.get_weight(), "KG")
        print("Delivery Fee:", self.get_delivery_fee(), "EGP")
        print("Destination Country:", self.__destination_country)
        print("Customs Fee:", self.__customs_fee, "EGP")
        print("Address:", self.get_destination().get_full_address())
        print("Estimated Cost:", self.get_estimated_cost(), "EGP")
class DeliveryCenter:
    def __init__(self, center_name=""):
        self.center_name = center_name
        self.__capacity = 20
        self.__shipments = [None] * self.__capacity
    def indexer(self, index, new_shipment=None):
        if index < 0 or index >= self.__capacity:
            return None
        if new_shipment is not None:
            self.__shipments[index] = new_shipment
        return self.__shipments[index]
    def add_shipment(self, shipment):
        for i in range(self.__capacity):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False
    def find_shipment(self, tracking_code):
        for item in self.__shipments:
            if item is not None and item.get_tracking_code() == tracking_code:
                return item
        return None
    def remove_shipment(self, tracking_code):
        for i in range(self.__capacity):
            if self.__shipments[i] is not None and self.__shipments[i].get_tracking_code() == tracking_code:
                self.__shipments[i] = None
                return True
        return False
    def print_all_shipments(self):
        print("\nDelivery Center", self.center_name)
        for item in self.__shipments:
            if item is not None:
                print("------------------------------")
                item.print_shipment()
def read_address():
    city = input("City: ")
    street = input("Street: ")
    building_number = int(input("Building Number: "))
    return DeliveryAddress(city, street, building_number)
def read_base_data():
    code = input("Tracking Code: ")
    desc = input("Description: ")
    weight = float(input("Weight (KG): "))
    fee = float(input("Delivery Fee: "))
    addr = read_address()
    return code, desc, weight, fee, addr
def main():
    center_name = input("Enter Delivery Center Name:\n")
    center = DeliveryCenter(center_name)
    print("\nStandard Shipment:")
    c1, d1, w1, f1, a1 = read_base_data()
    s1 = StandardShipment(c1, d1, w1, f1, a1)
    print("\nExpress Shipment:")
    c2, d2, w2, f2, a2 = read_base_data()
    extra_fee = float(input("Extra Fee: "))
    s2 = ExpressShipment(c2, d2, w2, f2, a2, extra_fee)
    print("\nInternational Shipment:")
    c3, d3, w3, f3, a3 = read_base_data()
    country = input("Destination Country: ")
    customs_fee = float(input("Customs Fee: "))
    s3 = InternationalShipment(c3, d3, w3, f3, a3, country, customs_fee)
    for sh in [s1, s2, s3]:
        if center.add_shipment(sh):
            print("Shipment Added Successfully.")
        else:
            print("Delivery Center is full.")
    print("\n--- Indexer ---")
    for i in range(3):
        item = center.indexer(i)
        if item is not None:
            item.print_shipment()
            print()
    center.print_all_shipments()
    search_code = input("\nEnter tracking code to search: ")
    found = center.find_shipment(search_code)
    if found is not None:
        found.print_shipment()
    else:
        print("Shipment not found.")
    remove_code = input("\nEnter tracking code to remove: ")
    if center.remove_shipment(remove_code):
        print("Shipment removed.")
    else:
        print("Shipment not found.")
    center.print_all_shipments()
main()