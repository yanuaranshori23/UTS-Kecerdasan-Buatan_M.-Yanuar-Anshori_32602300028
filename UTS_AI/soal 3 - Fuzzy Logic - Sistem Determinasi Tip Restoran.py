# ===================================================
# FUZZY LOGIC SYSTEM - RESTAURANT TIP CALCULATOR
# Sistem Penentuan Besar Tip Berdasarkan Food Quality dan Service Quality
# ===================================================

class FuzzyTipSystem:
    """
    Sistem Fuzzy Logic untuk menentukan persentase tip restoran
    berdasarkan kualitas makanan dan kualitas pelayanan
    """
    
    def __init__(self):
        """Inisialisasi Fuzzy Tip System"""
        pass
    
    def triangular_membership(self, x, a, b, c):
        """
        Hitung membership function untuk kurva segitiga
        
        Parameters:
        x: nilai input
        a: point awal segitiga
        b: point puncak segitiga
        c: point akhir segitiga
        
        Returns:
        float: nilai membership (0.0 - 1.0)
        """
        if x <= a or x >= c:
            return 0.0
        elif a < x <= b:
            return (x - a) / (b - a)
        else:  # b < x < c
            return (c - x) / (c - b)
    
    def fuzzify_food_quality(self, food_quality):
        """
        Fuzzifikasi untuk Food Quality
        
        Fuzzy Sets:
        - Bad: kurva segitiga (0, 0, 5)
        - Good: kurva segitiga (5, 10, 10)
        
        Parameters:
        food_quality: nilai food quality (0-10)
        
        Returns:
        dict: membership values untuk Bad dan Good
        """
        bad_membership = self.triangular_membership(food_quality, 0, 0, 5)
        good_membership = self.triangular_membership(food_quality, 5, 10, 10)
        
        return {
            'bad': bad_membership,
            'good': good_membership
        }
    
    def fuzzify_service_quality(self, service_quality):
        """
        Fuzzifikasi untuk Service Quality
        
        Fuzzy Sets:
        - Poor: kurva segitiga (0, 0, 5)
        - Excellent: kurva segitiga (5, 10, 10)
        
        Parameters:
        service_quality: nilai service quality (0-10)
        
        Returns:
        dict: membership values untuk Poor dan Excellent
        """
        poor_membership = self.triangular_membership(service_quality, 0, 0, 5)
        excellent_membership = self.triangular_membership(service_quality, 5, 10, 10)
        
        return {
            'poor': poor_membership,
            'excellent': excellent_membership
        }
    
    def apply_fuzzy_rules(self, food_fuzz, service_fuzz):
        """
        Aplikasi Fuzzy Rules
        
        Rule 1: IF Service is Poor OR Food is Bad THEN Tip is Low
        Rule 2: IF Service is Excellent AND Food is Good THEN Tip is High
        
        Parameters:
        food_fuzz: dict membership values food quality
        service_fuzz: dict membership values service quality
        
        Returns:
        dict: strength untuk Low dan High
        """
        # Rule 1: IF Service is Poor OR Food is Bad THEN Tip is Low
        # Operator OR menggunakan MAX
        tip_low_strength = max(service_fuzz['poor'], food_fuzz['bad'])
        
        # Rule 2: IF Service is Excellent AND Food is Good THEN Tip is High
        # Operator AND menggunakan MIN
        tip_high_strength = min(service_fuzz['excellent'], food_fuzz['good'])
        
        return {
            'low': tip_low_strength,
            'high': tip_high_strength
        }
    
    def defuzzify_cog(self, tip_rules):
        """
        Defuzzifikasi menggunakan Center of Gravity (COG)
        
        Fuzzy Sets Output:
        - Low: kurva segitiga (0, 0, 10), center = 5
        - High: kurva segitiga (10, 20, 20), center = 15
        
        Parameters:
        tip_rules: dict strength untuk Low dan High
        
        Returns:
        float: persentase tip hasil defuzzifikasi
        """
        low_center = 5
        high_center = 15
        
        low_strength = tip_rules['low']
        high_strength = tip_rules['high']
        
        # Jika tidak ada strength, return 0
        if (low_strength + high_strength) == 0:
            return 0.0
        
        # Center of Gravity Formula: Σ(center × strength) / Σ(strength)
        tip_percentage = (low_center * low_strength + high_center * high_strength) / \
                        (low_strength + high_strength)
        
        return tip_percentage
    
    def calculate_tip(self, food_quality, service_quality):
        """
        Hitung persentase tip utama
        
        Parameters:
        food_quality: nilai food quality (0-10)
        service_quality: nilai service quality (0-10)
        
        Returns:
        float: persentase tip (0-20)
        """
        # Langkah 1: Fuzzifikasi
        food_fuzz = self.fuzzify_food_quality(food_quality)
        service_fuzz = self.fuzzify_service_quality(service_quality)
        
        # Langkah 2: Aplikasi Fuzzy Rules
        tip_rules = self.apply_fuzzy_rules(food_fuzz, service_fuzz)
        
        # Langkah 3: Defuzzifikasi
        tip_percentage = self.defuzzify_cog(tip_rules)
        
        return tip_percentage
    
    def calculate_tip_with_details(self, food_quality, service_quality):
        """
        Hitung tip dengan menampilkan detail perhitungan setiap langkah
        
        Parameters:
        food_quality: nilai food quality (0-10)
        service_quality: nilai service quality (0-10)
        
        Returns:
        dict: detail perhitungan dan hasil akhir
        """
        print("=" * 60)
        print("FUZZY LOGIC SYSTEM - RESTAURANT TIP CALCULATOR")
        print("=" * 60)
        print(f"\nDiketahui:")
        print(f"  • Food Quality = {food_quality}")
        print(f"  • Service Quality = {service_quality}")
        
        # Langkah 1: Fuzzifikasi
        print(f"\n{'LANGKAH 1: FUZZIFIKASI (MEMBERSHIP FUNCTION)':=^60}")
        
        food_fuzz = self.fuzzify_food_quality(food_quality)
        service_fuzz = self.fuzzify_service_quality(service_quality)
        
        print(f"\nFood Quality = {food_quality}:")
        print(f"  • Bad (0, 0, 5): {food_fuzz['bad']:.4f}")
        print(f"  • Good (5, 10, 10): {food_fuzz['good']:.4f}")
        
        print(f"\nService Quality = {service_quality}:")
        print(f"  • Poor (0, 0, 5): {service_fuzz['poor']:.4f}")
        print(f"  • Excellent (5, 10, 10): {service_fuzz['excellent']:.4f}")
        
        # Langkah 2: Aplikasi Fuzzy Rules
        print(f"\n{'LANGKAH 2: APLIKASI FUZZY RULES':=^60}")
        
        tip_rules = self.apply_fuzzy_rules(food_fuzz, service_fuzz)
        
        print(f"\nRule 1: IF Service is Poor OR Food is Bad THEN Tip is Low")
        print(f"  • μ(Poor) = {service_fuzz['poor']:.4f}, μ(Bad) = {food_fuzz['bad']:.4f}")
        print(f"  • OR (max): max({service_fuzz['poor']:.4f}, {food_fuzz['bad']:.4f}) = {tip_rules['low']:.4f}")
        print(f"  → Tip is Low dengan strength {tip_rules['low']:.4f}")
        
        print(f"\nRule 2: IF Service is Excellent AND Food is Good THEN Tip is High")
        print(f"  • μ(Excellent) = {service_fuzz['excellent']:.4f}, μ(Good) = {food_fuzz['good']:.4f}")
        print(f"  • AND (min): min({service_fuzz['excellent']:.4f}, {food_fuzz['good']:.4f}) = {tip_rules['high']:.4f}")
        print(f"  → Tip is High dengan strength {tip_rules['high']:.4f}")
        
        # Langkah 3: Defuzzifikasi
        print(f"\n{'LANGKAH 3: DEFUZZIFIKASI (CENTER OF GRAVITY)':=^60}")
        
        low_center = 5
        high_center = 15
        
        print(f"\nUntuk Tip:")
        print(f"  • Low (0, 0, 10): Center = {low_center}, strength = {tip_rules['low']:.4f}")
        print(f"    Weighted: {low_center} × {tip_rules['low']:.4f} = {low_center * tip_rules['low']:.4f}")
        print(f"  • High (10, 20, 20): Center = {high_center}, strength = {tip_rules['high']:.4f}")
        print(f"    Weighted: {high_center} × {tip_rules['high']:.4f} = {high_center * tip_rules['high']:.4f}")
        
        tip_percentage = self.defuzzify_cog(tip_rules)
        
        numerator = low_center * tip_rules['low'] + high_center * tip_rules['high']
        denominator = tip_rules['low'] + tip_rules['high']
        
        if denominator > 0:
            print(f"\nHasil defuzzifikasi (COG):")
            print(f"  Tip = ({numerator:.4f}) / ({denominator:.4f}) = {tip_percentage:.2f}%")
        
        print(f"\n{'HASIL AKHIR':=^60}")
        print(f"Tip yang disarankan: {tip_percentage:.2f}%")
        print("=" * 60)
        
        return {
            'food_quality': food_quality,
            'service_quality': service_quality,
            'food_fuzz': food_fuzz,
            'service_fuzz': service_fuzz,
            'tip_rules': tip_rules,
            'tip_percentage': tip_percentage
        }


# ===================================================
# MAIN PROGRAM
# ===================================================

if __name__ == "__main__":
    # Inisialisasi Fuzzy Tip System
    fuzzy_system = FuzzyTipSystem()
    
    # Test Case 1: Contoh dari soal
    # Food Quality = 7, Service Quality = 3
    print("\n\nTEST CASE 1:")
    result1 = fuzzy_system.calculate_tip_with_details(7, 3)
    
    # Test Case 2: Makanan Bagus, Pelayanan Bagus
    print("\n\nTEST CASE 2: Makanan Bagus (10), Pelayanan Bagus (10)")
    result2 = fuzzy_system.calculate_tip_with_details(10, 10)
    
    # Test Case 3: Makanan Jelek, Pelayanan Jelek
    print("\n\nTEST CASE 3: Makanan Jelek (2), Pelayanan Jelek (2)")
    result3 = fuzzy_system.calculate_tip_with_details(2, 2)
    
    # Test Case 4: Rata-rata
    print("\n\nTEST CASE 4: Rata-rata (5), Rata-rata (5)")
    result4 = fuzzy_system.calculate_tip_with_details(5, 5)
    
    # Test Case 5: Makanan Bagus, Pelayanan Buruk
    print("\n\nTEST CASE 5: Makanan Bagus (9), Pelayanan Buruk (2)")
    result5 = fuzzy_system.calculate_tip_with_details(9, 2)
