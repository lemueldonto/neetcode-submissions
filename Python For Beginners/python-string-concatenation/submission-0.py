def concatenate(s1: str, s2: str) -> str:
    cont = s1 + s2
    if len(cont) > 10:
        return "Too long!"
    return cont



# do not modify below this line
print(concatenate("He", "llo"))
print(concatenate("Hello ", "world!"))
print(concatenate("Length", "of10"))
