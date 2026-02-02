from pyscript import document

def average(event=None):
    num1 = float(document.getElementById("num1").value)
    num2 = float(document.getElementById("num2").value)
    average = (num1+num2) / 2
    document.getElementById("average").innerText = "Average:" + str(average)

    if average >= 75 and average <= 100:
        document.getElementById("result").innerText = "Passed!"
        return

    if average < 75 and average >= 0:
        document.getElementById("result").innerText = "Failed..."
        return  
    if average < 0 or average > 100:
        document.getElementById("result").innerText = "Invalid Input"
        return
    else:
        document.getElementById("result").innerText = "Error"
        return