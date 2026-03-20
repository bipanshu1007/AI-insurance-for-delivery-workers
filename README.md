# AI-insurance-for-delivery-workers
# GigShield AI  
AI-Powered Parametric Insurance for Delivery Workers

---

## 🧩 Problem Statement
Delivery workers (Zomato, Swiggy, Amazon, etc.) often face income loss due to external factors like heavy rain, extreme heat, or pollution. Currently, there is no reliable system to compensate them for lost working hours caused by such disruptions.

---

## 👤 Target Persona & Scenario
### Persona:
Ravi, a food delivery partner working in a metro city.

### Scenario:
- Ravi plans to work 8 hours daily.
- Sudden heavy rainfall or extreme heat prevents him from completing deliveries.
- His daily earnings drop significantly.

### Solution:
GigShield AI automatically detects such disruptions and compensates Ravi for his lost income without requiring manual claim filing.

---

## 🔄 Application Workflow
1. User registers and selects a weekly insurance plan  
2. System calculates premium based on risk factors  
3. External data (weather/API) is continuously monitored  
4. If disruption threshold is met → claim is triggered automatically  
5. Fraud detection checks are applied  
6. Approved claims are processed and payout is simulated  
7. User can view all details on dashboard  

---

## 💰 Weekly Premium Model
- Premium is calculated weekly (aligned with gig worker earnings cycle)
- Factors considered:
  - Location risk (weather patterns)
  - Historical disruption frequency
  - Working hours

### Example:
- Low-risk area → ₹20/week  
- Medium-risk area → ₹40/week  
- High-risk area → ₹60/week  

---

## ⚡ Parametric Triggers
Claims are triggered automatically based on predefined conditions:

- Heavy Rainfall (above threshold mm)
- Extreme Heat (above temperature limit)
- High Pollution Levels (AQI threshold)

These triggers eliminate the need for manual claim requests.

---

## 🤖 AI/ML Integration
We integrate AI/ML in the following areas:

### 1. Premium Calculation
- Predict risk based on historical weather data
- Adjust weekly premium dynamically

### 2. Fraud Detection (Anti-Spoofing)
- Detect abnormal patterns like:
  - Multiple users claiming from same location
  - Sudden location jumps (GPS spoofing)
- Use anomaly detection logic

### 3. Risk Prediction
- Predict high-risk zones based on environmental trends

---

## 🛡️ Adversarial Defense & Anti-Spoofing Strategy

### Differentiation
We use behavioral and pattern-based analysis instead of relying only on GPS.

### Data Used
- Movement patterns  
- Device signals  
- Network/IP consistency  
- Historical user activity  
- Environmental validation  

### UX Balance
- Suspicious claims are flagged, not rejected immediately  
- Soft verification ensures genuine users are not penalized  

---

## 🧰 Tech Stack
- HTML, CSS, JavaScript (Frontend)
- Python (Backend & AI logic)
- C++ (Performance optimization)
- Weather API / Mock Data
- GitHub (Version Control)

---

## 🧱 Platform Choice
We chose a **Web-based platform** because:
- Easy accessibility across devices  
- No installation required  
- Faster development and testing  

---

## 🛠️ Development Plan
### Phase 1:
- Idea, design, and basic prototype

### Phase 2:
- Backend integration
- Automated claim system
- AI-based premium model

### Phase 3:
- Fraud detection improvements
- Dashboard & analytics
- Final deployment

---

## 🚀 Future Scope
- Real payment integration  
- Advanced AI models  
- Expansion to other gig sectors  
- Real-time data integration  

---
