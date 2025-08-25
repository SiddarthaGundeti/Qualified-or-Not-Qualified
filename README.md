# Qualified-or-Not-Qualified

Question Explanation:

Input: 50  40

Output: Qualified

The given program evaluates a student's qualification based on their marks in Maths (M) and Physics (P). The qualification criteria are as follows:

The marks in both subjects should be greater than 35.

Alternatively, the sum of the marks in both subjects should be at least 100.

Logical Approach:

Read Input:

Read the marks in Maths M.

Read the marks in Physics P.

Check Individual Subject Marks:

Verify if marks in both Maths and Physics are greater than 35.

Check Combined Marks:

Calculate the sum of the marks in Maths and Physics.

Verify if the sum is greater than or equal to 100.


Evaluate Qualification:

Combine the checks from step 2 and step 3 using a logical OR. If either condition is true, the student is considered qualified.

Output:

Print "Qualified" if the student meets either of the qualification criteria.

Otherwise, print "Not Qualified".

Example for Clarity:

If M = 30 and P = 70:

Neither M nor P are greater than 35, so the first condition is not met.

The sum of M and P is 100, which is greater than or equal to 100, so the second condition is met.

The output will be: Qualified
