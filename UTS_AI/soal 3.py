class FuzzyTipSystem:
    def triangular_membership(self, x, a, b, c):
        """Hitung membership function kurva segitiga"""
        if x <= a or x >= c:
            return 0
        elif a < x <= b:
            return (x - a) / (b - a)
        else:
            return (c - x) / (c - b)
    
    def calculate_tip(self, food_quality, service_quality):
        # Fuzzifikasi Food Quality
        food_bad = self.triangular_membership(food_quality, 0, 0, 5)
        food_good = self.triangular_membership(food_quality, 5, 10, 10)
        
        # Fuzzifikasi Service Quality
        service_poor = self.triangular_membership(service_quality, 0, 0, 5)
        service_excellent = self.triangular_membership(service_quality, 5, 10, 10)
        
        # Aplikasi Fuzzy Rules
        # Rule 1: IF Service is Poor OR Food is Bad THEN Tip is Low
        rule1_strength = max(service_poor, food_bad)
        
        # Rule 2: IF Service is Excellent AND Food is Good THEN Tip is High
        rule2_strength = min(service_excellent, food_good)
        
        # Defuzzifikasi menggunakan Center of Gravity
        low_center = 5
        high_center = 15
        
        if rule1_strength + rule2_strength == 0:
            return 0
        
        tip_percentage = (low_center * rule1_strength + high_center * rule2_strength) / \
                        (rule1_strength + rule2_strength)
        
        return round(tip_percentage, 2)

# Penggunaan
if __name__ == "__main__":
    fuzzy_system = FuzzyTipSystem()
    
    # Test dengan Food Quality = 7, Service Quality = 3
    tip = fuzzy_system.calculate_tip(7, 3)
    print(f"Food Quality: 7, Service Quality: 3")
    print(f"Tip yang disarankan: {tip}%")
    
    # Test cases lainnya
    print("\nTest Cases Tambahan:")
    test_cases = [(2, 2), (10, 10), (5, 5), (8, 9)]
    for food, service in test_cases:
        result = fuzzy_system.calculate_tip(food, service)
        print(f"Food: {food}, Service: {service} → Tip: {result}%")
