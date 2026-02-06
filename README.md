# Autonomous Insurance Claims Processing Agent

## Overview
This project implements a lightweight autonomous agent to process FNOL (First Notice of Loss) documents.

The agent:
- Extracts key claim-related fields from FNOL text
- Identifies missing mandatory fields
- Routes claims based on predefined business rules
- Produces a structured JSON output with clear reasoning

The solution is designed to be simple, explainable, and easy to extend.

---

## Problem Statement
Build an agent that:
- Extracts important insurance claim fields
- Detects missing or inconsistent data
- Classifies and routes claims
- Explains the routing decision

---

## Fields Extracted
- Policy Number  
- Policyholder Name  
- Date of Loss  
- Location of Loss  
- Description of Accident  
- Estimated Damage  
- Claim Type  
- Asset Type  

---

## Routing Rules Implemented
- Missing mandatory fields → **Manual Review**
- Suspicious keywords (fraud, staged, inconsistent) → **Investigation Flag**
- Injury-related claims → **Specialist Queue**
- Estimated damage < 25,000 → **Fast-track**
- Otherwise → **Standard Processing**

---

## Project Structure
