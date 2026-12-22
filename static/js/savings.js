
const savingsCtx = document.getElementById("savingsChart");

if(savingsCtx){

new Chart(savingsCtx,{

type:"bar",

data:{

labels:["Jan","Feb","Mar","Apr","May","Jun"],

datasets:[

{
label:"Without Solar",
data:[3200,3400,3300,3600,3500,3700],
backgroundColor:"#EF5350"
},

{
label:"With Solar",
data:[1500,1400,1300,1200,1100,1000],
backgroundColor:"#66BB6A"
}

]

}

});

}

