def f(text):
    #print(text)
    stack = []
    stack_closed = []
    brackets = ["(", ")", "[", "]", "{", "}"]

    for znak in text:
        stack.append(znak)
    while stack:
        char = stack.pop()
        if char in brackets:
            if char == ")" or char == "]" or char == "}":
                stack_closed.append(char)
            
            #print(stack_open)
            else: 
                if len(stack_closed) == 0:
                    return False 
                
                char_close = stack_closed.pop()
                if char == '(' and char_close == ")":
                    continue
                elif char == "[" and char_close == "]":
                    continue
                elif char == "{" and char_close == "}":
                    continue
                else: 
                    return False
    #print(stack)




    return True








if __name__ == "__main__":
    print(f("a(b[c]d)e"))