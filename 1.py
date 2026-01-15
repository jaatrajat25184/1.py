

"""
Algorithm: Arrange Clothes in an Almirah

1. Start

2. Take input:
   - Number of shelves (n)
   - List of clothes with attributes:
     category (formal, casual, traditional, etc.)
     usage frequency (daily, occasional, rare)
     size/volume of clothing

3. Group all clothes based on category.

4. Within each category, sort clothes by usage frequency:
   - Frequently used clothes first
   - Occasionally used clothes next
   - Rarely used clothes last

5. Assign shelves as follows:
   - Top shelves → Rarely used clothes
   - Middle shelves → Occasionally used clothes
   - Eye-level shelves → Frequently used clothes

6. Place similar categories together to reduce search time.

7. Fold or stack clothes neatly to maximize space utilization.

8. Ensure no shelf exceeds its capacity.

9. Label each shelf with its category name for quick identification.

10. End
"""
