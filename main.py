from pyscript import document

def compute_average(event):
    event.preventDefault()

    # Get grades
    english = float(document.getElementById("english").value)
    math = float(document.getElementById("math").value)
    science = float(document.getElementById("science").value)
    social_studies = float(document.getElementById("socstudies").value)
    filipino = float(document.getElementById("filipino").value)
    ict = float(document.getElementById("ict").value)

    total = english + math + science + social_studies + filipino + ict
    average = total / 6

    # Get name
    first = document.getElementById("firstName").value
    last = document.getElementById("lastName").value

    # Display result
    output = f"""
    <p><strong>Name:</strong> {first} {last}</p>
    <p>Your Computed Average is <strong>{round(average, 2)}</strong></p>
    """
    document.getElementById("output").innerHTML = output