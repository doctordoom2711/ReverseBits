def reverse_bits(num):
    """Reverse all bits in a number."""
    binary = bin(num)[2:]
    reversed_binary = binary[::-1]
    return int(reversed_binary, 2)


# Test
num = int(input("Enter a number: "))
result = reverse_bits(num)
print(f"Original: {num} ({bin(num)[2:]})")
print(f"Reversed: {result} ({bin(result)[2:]})")