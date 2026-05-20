# MyOperator Function Setup Guide

## Overview
Your bot needs to properly map template variables from the system prompt to the function parameters. The LLM will extract values from the conversation and populate these template variables.

---

## Function 1: check_inventory

### MyOperator Configuration

**Method:** GET

**URL:** `https://script.google.com/macros/s/YOUR_ID/exec`

**Query Parameters:**
```
action=check_inventory
gender={gender}
age_range={age_range}
```

### How It Works
1. **LLM extracts from conversation:**
   - Customer says: "It's for my 4-year-old daughter"
   - LLM extracts: `{gender}="girl"`, `{age_range}=4`

2. **LLM substitutes into template:**
   - Query parameter `gender={gender}` becomes `gender=girl`
   - Query parameter `age_range={age_range}` becomes `age_range=4`

3. **Final URL called:**
   ```
   https://script.google.com/macros/s/YOUR_ID/exec?action=check_inventory&gender=girl&age_range=4
   ```

### Backend Response Example
```json
{
  "action": "check_inventory",
  "success": true,
  "gender": "girl",
  "age_range": "2-4 years",
  "designs": [
    {
      "design_code": "BG21",
      "design_name": "Princess Palace",
      "price": 549,
      "quantity": 5
    }
  ]
}
```

### LLM Must Store From Response
- `{chosen_design_code}` = "BG21"
- `{chosen_design_name}` = "Princess Palace"
- `{chosen_price}` = 549
- `{available_quantity}` = 5

### Critical Rules
- ✅ Pass gender exactly as customer said it (bot/boys/girl/girls)
- ✅ Pass age_range as raw number (2, 3, 4, 5, 6)
- ❌ Never modify gender or age_range values
- ❌ Never call with missing parameters
- ❌ Call IMMEDIATELY after both gender and age collected (before any reply)

---

## Function 2: create_order

### MyOperator Configuration

**Method:** POST

**URL:** `https://script.google.com/macros/s/YOUR_ID/exec`

**Body (JSON):**
```json
{
  "action": "create_order",
  "name": "{customer_name}",
  "phone": "{whatsapp_number}",
  "design_code": "{chosen_design_code}",
  "quantity": "{chosen_quantity}",
  "price_per_piece": "{chosen_price}",
  "address": "{address}",
  "city": "{city}",
  "pincode": "{pincode}"
}
```

### How It Works
1. **LLM collects all values from conversation:**
   ```
   {customer_name} = "Priya Singh"
   {whatsapp_number} = "9876543210"
   {chosen_design_code} = "BG21" (from check_inventory response)
   {chosen_quantity} = 2
   {chosen_price} = 549 (from check_inventory response)
   {address} = "123 Main St, Mumbai"
   {city} = "Mumbai"
   {pincode} = "400001"
   ```

2. **LLM substitutes into body template:**
   ```json
   {
     "action": "create_order",
     "name": "Priya Singh",
     "phone": "9876543210",
     "design_code": "BG21",
     "quantity": "2",
     "price_per_piece": "549",
     "address": "123 Main St, Mumbai",
     "city": "Mumbai",
     "pincode": "400001"
   }
   ```

3. **Function is called with JSON body**

### Backend Response Example
```json
{
  "action": "create_order",
  "success": true,
  "order_id": "ORD-2024-0001",
  "message": "Order created successfully"
}
```

### Critical Rules
- ✅ ONLY call after all 6 pieces of information are collected AND confirmed
- ✅ {chosen_design_code} MUST be from check_inventory response
- ✅ {chosen_price} MUST be exact price from check_inventory response
- ✅ {whatsapp_number} must be digits only (remove +, -, spaces)
- ✅ {pincode} is 6 digits (no validation needed on your end)
- ❌ Never invent or guess design_code or price
- ❌ Never calculate price yourself
- ❌ Never pass NULL or empty values

### 6 Conditions That Must ALL Be True Before Calling
1. ✅ Customer explicitly said YES to order summary
2. ✅ {customer_name} has been collected and confirmed
3. ✅ {whatsapp_number} has been collected and confirmed
4. ✅ {address} has been collected and confirmed
5. ✅ {city} has been collected and confirmed
6. ✅ {pincode} has been collected and confirmed

---

## Template Variable Quick Reference

| Template Variable | Source | Example | Rules |
|---|---|---|---|
| {gender} | User input | "boy", "girl" | Exact as user said |
| {age_range} | User input | 4, 5, 3 | Number only, 2-6 |
| {chosen_design_code} | check_inventory API | "BG21", "BD22" | From API response only |
| {chosen_design_name} | check_inventory API | "Princess Palace" | From API response only |
| {chosen_price} | check_inventory API | 549, 578 | Exact from API, never calculate |
| {available_quantity} | check_inventory API | 5, 10 | From API response only |
| {chosen_quantity} | User input | 1, 2, 3 | Number, ≤ available_quantity |
| {customer_name} | User input | "Priya Singh" | Full name |
| {whatsapp_number} | User input | "9876543210" | Digits only, no +/- space |
| {address} | User input | "123 Main St" | Full address |
| {city} | User input | "Mumbai" | City name |
| {pincode} | User input | "400001" | 6 digits |

---

## Debugging Checklist

### If LLM is not calling check_inventory:
- ❌ Does the prompt have the VARIABLE MAPPING TABLE (Section 2)?
- ❌ Is STAGE 1 clearly telling it to call "immediately"?
- ❌ Check that age_range is being extracted as a NUMBER not string

### If check_inventory is called with wrong values:
- ❌ Is {gender} being passed exactly as customer said?
- ❌ Is {age_range} being passed as a number?
- ❌ Check the prompt doesn't have "[gender]" (brackets) instead of "{gender}" (braces)

### If LLM is not calling create_order:
- ❌ Are all 6 conditions explicitly listed in the prompt?
- ❌ Is customer confirmation ("YES to order") being detected?
- ❌ Are all fields being collected before attempting call?

### If create_order is called with wrong design_code/price:
- ❌ Is {chosen_design_code} coming from API response (STAGE 1)?
- ❌ Is {chosen_price} coming from API response (STAGE 1)?
- ❌ Check that prompt is NOT allowing LLM to invent these values

---

## Conversation Flow Diagram

```
USER: "It's for my 4-year-old daughter"
  ↓
BOT EXTRACTS: gender="girl", age_range=4
  ↓
BOT CALLS: check_inventory(gender=girl, age_range=4)
  ↓
API RETURNS: designs array with BG21, Princess Palace, ₹549
  ↓
BOT STORES: chosen_design_code=BG21, chosen_price=549
  ↓
BOT SHOWS: "We have Princess Palace - ₹549 each. Interested?"
  ↓
USER: "Yes, I want 2"
  ↓
BOT ASKS: "What's your name, number, address, city, pincode?"
  ↓
USER: [Provides all details]
  ↓
BOT CONFIRMS: "Order for 2x Princess Palace, ₹1098 total, to [address]?"
  ↓
USER: "Yes"
  ↓
BOT CALLS: create_order with all {variables} populated
  ↓
API RETURNS: success=true, order_id=ORD-2024-0001
  ↓
BOT SHOWS: "Your order is confirmed! Order ID: ORD-2024-0001"
```

---

## Next Steps

1. **Update System Prompt** in MyOperator with the corrected prompt.yaml content
2. **Verify Query Parameters** in check_inventory match:
   - `gender={gender}`
   - `age_range={age_range}`
3. **Verify POST Body** in create_order matches the schema above
4. **Test Conversation** with examples:
   - Example 1: "For my 3-year-old son" → should trigger check_inventory
   - Example 2: After order confirmed → should trigger create_order
5. **Monitor Function Calls** in MyOperator logs to ensure variables are being substituted correctly

