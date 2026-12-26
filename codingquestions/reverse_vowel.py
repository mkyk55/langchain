def is_vowel(ch):
    return ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u'

def reverse_vowels(s):
    char = list(s)
    print(char)
    left, right = 0, len(s)-1

    while left < right:
        while left < right and not is_vowel(char[left]):
            left +=1
        while left < right and not is_vowel(char[right]):
            right -=1  

        char[left], char[right] = char[right], char[left]
        left += 1
        right -= 1

    return ''.join(char)
            
result = reverse_vowels("programmingofhjdinknceowdnsnflsldsoernvknfdkvnkfdnlkddsfdshfjhsljflksjdflksjlkfjslkfjslkdfkdnlkfdgrlgslkcflkjflejojsjelsjfcejtojretlndwkooreturoiju d/jzfflkjglijrgjrjfs;kda;kdoajeifslkldsfldsm;ldv")    
print(result)