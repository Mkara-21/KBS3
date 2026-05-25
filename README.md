# Medical Expert Diagnosis System

## Project Description
This project is a simple intelligent medical expert system designed to help identify various possible illnesses based on a patient's self analysis and reported symptoms. It demonstrates how medical facts and clinical rules can be modeled computationally using, Python data formats and processed via a forward-chaining inference engine.

## Objectives
THe system is meant to successfully achieves the following:
*  Represent medical facts and dynamic logical implications using production rules.
*  Apply an automated pattern-matching process to evaluate input variables against the production rule data structure.
*  Graphically model multi-entity relationships within a healthcare diagnostic domain using a Semantic Network.

## Knowledge Base Components
### 1. Symptoms Used
1. Fever
2. Headache
3. Cough
4. Chest Pain
5. Sneezing
6. Runny Nose
7. Fatigue
8. Sore Throat
9. Vomiting
10. Diarrhea

### 2. Diseases Detected
* Malaria
* Pneumonia
* Flu
* Food Poisoning

### 3. Rules Applied
The inference engine evaluates patient conditions based on the following strict IF-THEN propositional production rules:
* **Rule 1:** IF Fever **AND** Headache **AND** Fatigue $\rightarrow$ **Malaria**
* **Rule 2:** IF Cough **AND** Chest Pain **AND** Fatigue $\rightarrow$ **Pneumonia**
* **Rule 3:** IF Sneezing **AND** Runny Nose **AND** Sore Throat $\rightarrow$ **Flu**
* **Rule 4:** IF Vomiting **AND** Diarrhea **AND** Fatigue $\rightarrow$ **Food Poisoning**

## Technologies Used
* **Programming Language:** Python 3.x
* **Development Environment:** Visual Studio Code (VS Code)
* **Modeling Tools:** Draw.io (for Semantic Network design)
* **Version Control:** Git & GitHub

## How to Run the Program
### Prerequisites
Make sure you have Python 3 installed on your computer. You can check this by running the following command in your terminal:
```bash
python --version