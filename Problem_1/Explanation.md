### Question, Problem Number 1: Multiples of 3 or 5
*******
#### The question states:

If we list all the natural numbers below `10` that are multiples of `3` or `5`, we get `3, 5, 6` and `9`.
The sum of these multiples is `23`.
Find the sum of all the multiples of `3` or `5` below `1000`

### Solution
In order to find the solution to this problem we must first figure out how to find if a number is the multiple of another number. One way we could find it out is by using the `%` (modulus) operator. The modulus operator returns the remainder of the division between two numbers. We know its a multiple if the remainder is equal to 0 since that means that it divided perfectly. Now all we do is loop through the range of numbers and apply that check to all of them. While we are doing that we add the ones that are multiples inside a list. In order to find the sum we can use the built in `sum()` function from python and return that value.
