# -*- coding: utf-8 -*-
"""
Created on Thu Feb 26 16:36:48 2026

@author: YADNYESH
"""
#pip install regex
import re
#BASIC CHARACHTER
#1. .(dot)-matches any character except newline
print(re.findall(r"a.c","abc aac acc adc a-c "))
#output['abc', 'aac', 'acc', 'adc', 'a-c']
'''
a- match the letter 'a'
.- match any one character (except newline \n)
c- match the letter 'c'
so overall, it's looking for three-character strings where:
the first letter is 'a'
the last letter is 'c'    
the middle can be any character
abc (a + any character b + c)
aac (a + any character a + c)
acc (a + any character c + c)
adc (a + any character d + c)
a-c (a + any character - + c)
'''
######################################
#2. \d -digit
print(re.findall(r"\d+","123 abc 456"))
#output['123', '456']
'''
pattern:\d+
Breakdown:
\d - Matches any digit from 0 to 9.
+ - The plus quntifier means "one or more" of the precceding element (in this case, digits ). so \d+ matches one or more digits in a row. 
This pattern will match:
A sequence of one or more digits.

Word  Matches \d+?   why?
123     Yes         Three digits, so it matches \d+
abc     No             No digits here
456     Yes         Three digits, so it matches \d+ 
'''
#################################
#3. \D -non digit (matches "a" in "a5)
print(re.findall(r"\D+","123 abc 456"))
#output [' abc ']
'''
pattern:\D+
Breakdown:
\D - Matches any non digit.
+ - The plus quntifier means "one or more" of the precceding element (in this case, digits ). so \d+ matches one or more digits in a row. 
This pattern will match:
A sequence of one or more digits.

Word  Matches \d+?   why?
123     NO         Three digits, so it does not matches \D+
abc     Yes             Non digits here
456     NO         Three digits, so it  does not matches \D+ 

'''
#############################3
#4. \w -word character (alphanumeric + _) (matches"a" in "a!")
print(re.findall(r"\w+","a_b 123 @!"))
#output['a_b', '123']
'''
pattern: \w+
Breakdown:
\w -matches any"word character". that includes:
all letters:a-z,A-Z
the underscore:_
'''
#####################################
#5.\W- non-word character
print(re.findall(r"\W+","a_b 123 @!"))
#output[' ', ' @!']
#######################
#6.\s-whitespace
print(re.findall(r"\s+","a b\tc\nd"))
#output[' ', '\t', '\n']    
#########################
#7. \S-non-whitespace
print(re.findall(r"\S+","a b\tc\nd"))
#output['a', 'b', 'c', 'd']
###########################
#ANCHORS
import re
#8.^(caret)-matches start of string
print(re.findall(r"^Hello","Hello World\n Hello Python"))
#output['^Hello']
###############
#9 $-(dollar) matches end of the string
print(re.findall(r"Python$","Hello Python")) 
#output:['Python]
############################3
#10 \b matches:word boundary
#Before the first letter\number of a road
text="Hello world! Welcome to regex."
matches = re.findall(r"\b\w+\b",text)    
print(matches)

#The \b on both ends ensures that it matches whole word (letter and digits)
text = "I love Python and python is great!"
matches =re.findall(r"\bPython\b",text)
print(matches)

text="I like Python and Java"
matches= re.findall(r"\bPython\b",text)
print(matches)
###################################
#11.\B matches=non-word boundary
text="Educational"
matches= re.findall(r"\Bcat\B",text)
print(matches)
##########################
27-02-26
#QUANTIFIERS#
#12. *(Asterisk)-0 or more of the preceding charater
print(re.findall(r"ab*c","ac abc abbc abbbc"))
#output['ac', 'abc', 'abbc', 'abbbc']
################
#13. +(plus)-1 or more of the precending character
print(re.findall(r"ab+c","ac abc abbc abbbc"))
#output:['abc', 'abbc', 'abbbc']
##################
#14. ?(Question mark)-0 or 1 of the preceding mark
print(re.findall(r"ab?c","ac abc abbc abbbc"))
#output:['ac', 'abc']
############################
#15.{} (curly braces)-exact or range of repetitions
print(re.findall(r"ab{2}c","abc abbc abbbc abbbbc")) 
#output:['abbc']
##########################
#16.[] (square bracket)-either b or c character set
print(re.findall(r"a[bc]d","abd acd aad aed"))
#output:['abd', 'acd']
#####################
#17.[^] (negated set)- not in the set 
print(re.findall(r"a[^bc]d","aad aed acd abd"))
#output:['aad', 'aed']
############################
#18.() (paranthesis)-grouping
print(re.findall(r"(ab)+","abab ab ababab"))
#output:['ab', 'ab', 'ab']
###############
#19. |(pipe)-logical OR
print(re.findall(r"cat|dog"," I have a cat and a dog"))
#output:['cat', 'dog']
############################
#20.re.sub()-substitute using regex
text ="My Number is 123-456-7890"
print(re.sub(r"\d{3}-\d{3}-\d{4}","***-***-****",text))
#output:My Number is ***-***-****
#######################
#21. re.split()-split by pattern(word-tokanisation)
print(re.split(r"[,;]","apple,banana;grape,orange"))
#output:['apple', 'banana', 'grape', 'orange']
###########################
import re
chat1='Hello, I am having an issue with my order # 412889912'

pattern = 'order [^\d]*(\d*)'
matches = re.findall(pattern, chat1)
matches
'''
order 
matches the exact string "order". this ensures that the pattern starts with this word
[^\d]*
[^\d]: define a character set,^ inside the brackets negate the set(i.e.,"not")
\d represent any digit (0-9). 
* means "zero or more" of the preceding character set
this part of the pattern matches any character that are NOT digits(0-9)after 
(\d*) '''
#################
chat2=' I have a problem with my order number 412889912'
#pattern = 'order[^\d]*(\d)*
pattern ='order  number (\d*)'
matches = re.finall(pattern, chat2)
matches
#######################
chat3='My order 412889912 is having an issue, I was charged 300$ when online it says 280$'
pattern = 'order (\d*)'
matches = re.finall(pattern, chat3)
matches
##############################
#Function()
import re
def get_pattern_match(pattern,text):
    matches = re.findall(pattern, text)
    if matches:
        return matches[0]

get_pattern_match('order[^\d]*(\d*)',chat1)
#output:'412889912'

###########################
#retrieve email id and phone
chat1 = 'you ask lot of questions   1235678912, abc@xyz.com'
chat2 = 'here it is: (123)-567-8912, abc@xyz.com'
chat3 = 'yes, phone: 1235678912 email: abc@xyz.com'
get_pattern_match('[a-zA-Z0-9_]*@[a-z]*\.[a-zA-Z0-9]*',chat1)

get_pattern_match('[a-zA-Z0-9_]*@[a-z]*\.[a-zA-Z0-9]*',chat2)

get_pattern_match('[a-zA-Z0-9_]*@[a-z]*\.[a-zA-Z0-9]*',chat3)
#################################





