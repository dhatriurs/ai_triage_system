# AI-Based Triage Prediction System (LLM-Based)

## Project Overview
The AI-Based Triage Prediction System is designed to assist healthcare staff by automatically classifying patients into appropriate triage categories based on vital signs and symptoms. The system predicts patient urgency and assigns one of the following triage levels:

- 🔴 Red – Critical  
- 🟡 Yellow – Serious  
- 🟢 Green – Stable  

The project follows a *Large Language Model (LLM)-based reasoning approach* inspired by instruction-tuned models such as *GPT-3.5. For reliable local execution, LLM reasoning is **simulated* while maintaining the same decision-making workflow.

---

## Objective
- Analyze patient vital signs and symptoms  
- Predict the appropriate triage category  
- Generate an explanation for each prediction  
- Store patient data and triage results in a single MongoDB database  
- Demonstrate an LLM-based reasoning approach for medical triage  

---

## Model Used
- *Model Type:* LLM-based reasoning system  
- *Inspired by:* GPT-3.5 (instruction-tuned LLM)  
- *Execution:* Locally simulated LLM inference  
- *Traditional ML:* Not used  

The system follows a prompt-style reasoning workflow rather than a trained classifier.

---

## Input Details
The system accepts the following patient inputs:
- Pulse rate  
- Oxygen saturation level  
- Body temperature  
- Chest pain (Yes/No)  
- Breathlessness (Yes/No)  
- Symptoms (free-text description)  

All inputs are treated as contextual information similar to an LLM prompt.

---

## Output Details
The system produces:
- Triage Category: Red / Yellow / Green  
- Reason for the predicted triage decision  

---

## Dataset Description
No real medical dataset is used. The system relies on *synthetic patient data* created using standard clinical triage guidelines. This approach ensures patient privacy and ethical compliance.

---

## Triage Classification Logic

### Green – Stable
Patients are classified as Green when oxygen levels and body temperature are within normal ranges, chest pain and breathlessness are absent, and no serious symptoms are reported.

### Yellow – Serious
Patients are classified as Yellow when oxygen levels are slightly reduced, body temperature is elevated, or symptoms such as fever or breathlessness are present. These patients require medical attention and monitoring.

### Red – Critical
Patients are classified as Red when oxygen levels are critically low, chest pain or severe breathlessness is present, or symptoms indicate a life-threatening condition that requires immediate medical intervention.

---

## System Architecture
The project follows a *three-tier architecture*:

### Presentation Layer
Provides the user interface for entering patient vitals and viewing the triage result.

### Application Layer
Implements the LLM-based reasoning logic using a Flask backend.

### Data Layer
Stores patient records and triage predictions in MongoDB.

---

## Technologies Used
- *Programming Language:* Python  
- *Backend Framework:* Flask  
- *Database:* MongoDB  
- *Architecture Style:* LLM-based reasoning  
- *Execution Environment:* Local system  

---

## Database Usage
MongoDB stores the following information for each prediction:
- Patient vital signs  
- Symptoms  
- Predicted triage category  
- Explanation (reason)  
- Timestamp  

---

## How to Run the Project
1. Ensure Python and MongoDB are installed  
2. Start the MongoDB service  
3. Run the application: python app.py
4. Open a browser and navigate to: http://127.0.0.1:5000

---

## Future Enhancements
- Integration with real LLM APIs  
- Dashboard for triage history  
- Statistical analysis of triage outcomes  
- Cloud deployment  

---
 
---

## Note
This project is developed for academic and research purposes only and should not be used for real-world medical diagnosis or treatment.