class Solution {
    public boolean isPalindrome(int x) {
        if (x < 0) {
            return false;
        } 
        if (x != 0 && x % 10 == 0) {
            return false;
        }
        int reverse_half = 0;
        while (x > reverse_half) {
            reverse_half = x % 10 + reverse_half * 10;
            x = x / 10;
        }
        return x == reverse_half || reverse_half / 10 == x;
    }
}