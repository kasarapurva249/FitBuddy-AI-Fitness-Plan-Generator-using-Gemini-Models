async function generatePlan(event) {

event.preventDefault();

const data = {

name: document.getElementById("name").value,
age: document.getElementById("age").value,
weight: document.getElementById("weight").value,
goal: document.getElementById("goal").value,
intensity: document.getElementById("intensity").value

};

const response = await fetch("/generate-plan", {

method: "POST",
headers: {
"Content-Type": "application/json"
},
body: JSON.stringify(data)

});

const result = await response.json();

document.getElementById("planResult").innerText = result.plan;

document.getElementById("tipResult").innerText = result.tip;

}