from question import Question
try:
    q1=Question(1,"Who is Deadpool?",["Hero","Villain","Anti-Hero",'None'],"Anti-Hero")
    print(q1.id)
    print(q1.question)
    print(q1.options)
    print(q1.answer)
except ValueError as e:print("Error:",e)
