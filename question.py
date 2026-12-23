class Question:
    def __init__(self,id:int,question:str,options:list[str],answer:str) ->None:
        if id<=0:
            raise ValueError("ID must be a positive integer.")
        if len(options) < 2:
            raise ValueError("There must be at least two options.")
        if answer not in options:
            raise ValueError("Answer must be one of the options.")
        self.id = id
        self.question = question
        self.options = options
        self.answer = answer