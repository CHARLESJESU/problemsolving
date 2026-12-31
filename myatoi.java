/*
 * Problem Statement: String to Integer (atoi) (LeetCode 8)
 *
 * Implement the myAtoi(String s) function, which converts a string to a
 * 32-bit signed integer.
 *
 * Algorithm:
 * 1. Whitespace: Ignore any leading whitespace (' ').
 * 2. Signedness: Determine the sign by checking if the next character is '-'
 *    or '+' (assume positive if neither is present).
 * 3. Conversion: Read digits until the next non-digit character or the end
 *    of the string is reached, skipping leading zeros. If no digits are read,
 *    return 0.
 * 4. Rounding (Overflow): Clamp the integer to the 32-bit signed integer
 *    range [-2^31, 2^31 - 1] (i.e., [Integer.MIN_VALUE, Integer.MAX_VALUE]).
 *
 * Return the final integer.
 */
import java.util.ArrayList;

public class myatoi {
    public static void main(String[] args) {
        System.out.print(myatoianswer("1337c0d3"));
    }
    static int myatoianswer(String s){
       int i=0;
       while(i<s.length() && s.charAt(i)==' '){
        i++;
       }
       if(i==s.length()){
        return 0;
       }
       int sign=1;
       if(s.charAt(i)=='+'){
        i++;
       }
       if(s.charAt(i)=='-'){
        sign=-1;
        i++;
       }
       long res=0;
       while(i<s.length() && Character.isDigit(s.charAt(i))){
        int digit=s.charAt(i)-'0';
        res=res*10+digit;
               if(sign*res>=Integer.MAX_VALUE){
        return Integer.MAX_VALUE;
       }
       if(sign*res<=Integer.MIN_VALUE){
        return Integer.MIN_VALUE;
       }
        i++;
       }



       return (int)(sign*res);
    }
}
