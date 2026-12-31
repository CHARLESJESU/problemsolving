def power(base, powele):
    if powele==1:
        return base
    return base*power(base,powele-1)
print(power(3,4))