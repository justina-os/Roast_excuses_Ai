async function sendExcuse(){

    const button = document.querySelector("button")

    button.disabled = true
    button.innerText = "Roasting..."

    const excuse =
        document.getElementById("excuse").value

    const response = await fetch(
        "http://127.0.0.1:8000/roast",
        {
            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                text: excuse
            })
        }
    )

    const data = await response.json()

    document.getElementById("result").innerText =
        data.response

    button.disabled = false
    button.innerText = "Roast Me"
}