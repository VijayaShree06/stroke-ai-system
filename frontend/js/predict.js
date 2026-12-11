document.addEventListener("DOMContentLoaded", function () {

    console.log("JS LOADED");

    // =========================
    // ELEMENTS
    // =========================
    const predictionForm = document.getElementById("predictionForm");
    const riskResult = document.getElementById("riskResult");
    const mriSection = document.getElementById("mriSection");

    const mriResult = document.getElementById("mriResult");
    const analyzeBtn = document.getElementById("analyzeBtn"); // NEW
    const fileInput = document.getElementById("image");

    // =========================
    // STROKE RISK PREDICTION
    // =========================
    predictionForm.addEventListener("submit", async function(e){

        e.preventDefault();  // 🚫 STOP PAGE REFRESH

        console.log("Prediction form submitted");

        // Reset MRI section
        mriSection.style.display = "none";
        mriResult.innerHTML = "";
        fileInput.value = "";

        const data = {
            gender: Number(document.getElementById("gender").value),
            age: Number(document.getElementById("age").value),
            hypertension: Number(document.getElementById("hypertension").value),
            heart_disease: Number(document.getElementById("heart_disease").value),
            ever_married: Number(document.getElementById("ever_married").value),
            work_type: Number(document.getElementById("work_type").value),
            Residence_type: Number(document.getElementById("Residence_type").value),
            avg_glucose_level: Number(document.getElementById("avg_glucose_level").value),
            bmi: Number(document.getElementById("bmi").value),
            smoking_status: Number(document.getElementById("smoking_status").value)
        };

        try{

            const response = await fetch("http://127.0.0.1:5000/predict",{
                method:"POST",
                headers:{
                    "Content-Type":"application/json"
                },
                body: JSON.stringify(data)
            });

            if (!response.ok) {
                throw new Error("Prediction API failed");
            }

            const result = await response.json();

            riskResult.innerHTML = `
            <h3>Stroke Risk Result</h3>
            <p><strong>Risk Level:</strong> ${result.risk_level}</p>
            <p><strong>Probability:</strong> ${result.probability}</p>
            `;

            // Show MRI section only if needed
            if(result.risk_level === "Moderate" || result.risk_level === "High"){
                mriSection.style.display = "block";
            }

        } catch(error){

            console.error("Prediction Error:", error);
            riskResult.innerHTML = "Error contacting AI server";

        }

    });


    // =========================
    // MRI ANALYSIS (NO FORM SUBMIT — BUTTON CLICK ONLY)
    // =========================
   analyzeBtn.addEventListener("click", async function(e){
    e.preventDefault();
    e.stopPropagation();
    console.log("MRI BUTTON CLICKED");

        if (!fileInput.files[0]) {
            mriResult.innerHTML = "Please select an image";
            return;
        }

        const formData = new FormData();
        formData.append("file", fileInput.files[0]);

        try{
            console.log("ABOUT TO FETCH");
            const response = await fetch("http://127.0.0.1:5000/predict-mri",{
                method:"POST",
                body: formData
            });
console.log("FETCH DONE", response.status);
            if (!response.ok) {
                throw new Error("MRI API failed");
            }

            const data = await response.json();
            
            console.log("MRI RESULT:", data);

            mriResult.innerHTML = `
            <h3>MRI Analysis Result</h3>
            <p><strong>Status:</strong> ${data.prediction}</p>
            <p><strong>Probability:</strong> ${data.probability}</p>
            <p><strong>Severity:</strong> ${data.severity}</p>
            `;

        } catch(error){

            console.error("MRI ERROR:", error);
            mriResult.innerHTML = "MRI analysis failed";
            return;
        }

    });

});