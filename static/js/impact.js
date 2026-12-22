
const impactCtx = document.getElementById("impactChart");

if(impactCtx){

new Chart(impactCtx,{

type:"doughnut",

data:{

labels:["Clean Energy","Grid Energy"],

datasets:[

{
data:[70,30],
backgroundColor:["#4CAF50","#E53935"]
}

]

}

});

}

