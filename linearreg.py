
def LinReg(X, Y):
    w = 6
    b = 7

    for i in range(1000):
        total_w = 0
        total_b = 0
        for x, y in zip(X, Y):
            prediction = w * x + b
            error = prediction - y
            total_w += error * x
            total_b += error
        err_w = (total_w / len(X)) * 0.01
        err_b = (total_b / len(X)) * 0.01
        w -= err_w
        b -= err_b
    return w, b

X = [7, 3, 1, 0.5]  #Test data
Y = [1, 3, 7, 10]   

w, b = LinReg(X, Y)
print(f"Angle: {w:.2f}, Constant: {b:.2f}")




    







    