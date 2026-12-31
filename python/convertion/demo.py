# s = "10-20-30-40-50"
# answers = s.split("-")
# result=[int(answer) for answer in answers ]
# print(result)
# print(len(result))

# words = ["Amazon", "is", "a", "great", "company"]
# answer=" ".join(words)
# print(answer)

# s = "I   love    Python   programming"
# answer=s.split()
# result=" ".join(answer) 

# s = "apple,banana,mango"
# answer=s.split(',')
# result=" | ".join(answer)
# print(result)

# s = "hello"
# temp=[]
# for i in s[:]:
#     temp.append(i)
# print(temp)
# # or
# print(list(s))

# s = "10 20 30 40 50"
# answer=s.split()
# result=[int(answer)*2 for answer in answer]
# print(result)

# n = 58321
# n=str(n)
# result=[int(answer) for answer in n]
# print(result)

# nums = [5, 8, 3, 2, 1]
# answr=""
# for i in nums:
#     answr+=str(i)

# print(type(answr))

# s = "10,20,30,40,50"
# answer=s.split(',')
# answer.reverse()
# result="-".join(answer)
# print(result)

# s = "  apple, banana , mango,orange  "
# answers=s.split(',')
# answer=[answer.strip() for answer in answers]

# print(answer)

s = "apple,,banana,,,mango,orange,"
answer=s.split(',')
result=[x for x in answer if len(x)!=0]
print(result)
s = "ID45-Age20-Room8"
result=[int(x) for x in list(s) if x.isdigit()]
print(result)

# s = "ID45-Age20-Room8"
# result=[]
# temp=""
# for i in range(len(s)):
#     if s[i].isdigit():
#         temp += s[i]
#     else:
#         if temp:
#             result.append(int(temp))
#         temp=""
# if temp:
#     result.append(int(temp))
# print(result)

# s = "I love Python programming"
# answer=s.split()
# answer.reverse()
# result=" ".join(answer)
# print(result)

# s = "I love Python programming"
# result=[answer[::-1] for answer in s.split()]
# print(" ".join(result))

# s = "name=Charles,age=20,city=Chennai"
# temp=s.split(",")
# dict={}
# for s in temp:
#     k,v=s.split('=')
#     dict[k]=v
# print(dict)
# result=[]
# for k,v in dict.items():
#     result.append(k+'='+v)
# print(",".join(result))

# s = "Charles:85,John:72,David:91,Alex:64"
# temp=s.split(",")
# dict={}
# for s in temp:
#     k,v=s.split(':')
#     dict[k]=v
# result={}
# for k,v in dict.items():
#     if int(v)>=75:
#         result[k]=v
# result={k:v for k,v in sorted(result.items(), key=lambda x: int(x[1]), reverse=True)}
# print(result)
# answer=[]
# for k,v in result.items():
#     answer.append(k+'='+v)
# print(",".join(answer))

# s = "apple:10,banana:5,apple:7,mango:12,banana:8,apple:3"
# temp=s.split(',')
# dict={}
# for answer in temp:
#     k,v=answer.split(":")
#     dict[k]=dict.get(k,0)+int(v)
# dict={k:v for k,v in sorted(dict.items(),key=lambda x:x[1],reverse=True)}
# print(dict)

# s = "ERROR:user1:404|SUCCESS:user2:200|ERROR:user3:500|ERROR:user1:403|SUCCESS:user4:201"
# s=s.split('|')
# temp=[x for x in s if x.startswith("ERROR")]
# dict={}
# for temps in temp:
#     _,u,ec=temps.split(':')
#     if u in dict.keys():
#         dict.get(u).append(int(ec))
#     else:
#         dict[u]=[int(ec)]
# print(dict)

# s = "a:b:c:d"

# print(s.split(":", 1))  # ['a', 'b:c:d']

# s = "name=Charles"

# a, b, c = s.partition("=")

# print(a)  # name
# print(b)  # =
# print(c)  # Charles

# pairs = [('apple', 10), ('banana', 20)]

# data = dict(pairs)  # {'apple': 10, 'banana': 20}

names = "Charles,John,David,Alex"
scores = "85,72,91,85"

# {
#     85: ["Charles", "Alex"],
#     72: ["John"],
#     91: ["David"]
# }
names=names.split(',')
scores=list(map(int,scores.split(',')))
dict={}
for s,n in zip(scores,names):
    if s in dict:
        dict.get(s).append(n)
    else:
        dict[s]=[n]

print(dict)