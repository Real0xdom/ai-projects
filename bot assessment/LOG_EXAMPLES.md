# Google Apps Script Log Examples

## Example 1: Successful check_inventory Request

### Scenario
Bot receives: "It's for my 3-year-old daughter"

### Complete Log Output
```
═══════════════════════════════════════════════
[2024-05-04T14:32:15.123Z] REQUEST_ID: REQ-1714838535123-abc456def
[doGet] ⬇️  INCOMING GET REQUEST
Full request object: {"action":"check_inventory","gender":"girl","age_range":"3"}
[doGet] Extracted parameters:
  • action: check_inventory
  • gender: girl
  • age_range: 3
[doGet] ✅ Action recognized: check_inventory
[doGet] 📞 Calling checkInventory function...

[checkInventory] 🔍 Starting inventory check | Request: REQ-1714838535123-abc456def
[checkInventory] Raw inputs:
  • gender (raw): "girl"
  • age_range (raw): "3"
[checkInventory] Normalization results:
  • gender: "girl" → "girls"
  • age_range: "3" → "2-4 years"
[checkInventory] ✅ Validation passed
[checkInventory] ✅ Spreadsheet loaded
[checkInventory] ✅ Sheet "Inventory" found
[checkInventory] 📊 Sheet contains 6 total rows (including header)
[checkInventory] Header row: ["Gender","Age","Design Code","Design Name","Price","Quantity"]
[checkInventory] Row 1:
  Gender: "boys" | Age: "2-4 years" | Code: "BD21" | Name: "Dino Dream" | Price: 549 | Qty: 3
  Matching: gender=false | age=true | qty>0=true
[checkInventory] Row 2:
  Gender: "girls" | Age: "2-4 years" | Code: "BG21" | Name: "Princess Palace" | Price: 549 | Qty: 5
  Matching: gender=true | age=true | qty>0=true
  ✅ MATCHED - Added to designs array
[checkInventory] Row 3:
  Gender: "girls" | Age: "2-4 years" | Code: "BG22" | Name: "Fairy Tale" | Price: 578 | Qty: 2
  Matching: gender=true | age=true | qty>0=true
  ✅ MATCHED - Added to designs array
[checkInventory] Row 4:
  Gender: "boys" | Age: "4-6 years" | Code: "BD22" | Name: "Adventure Explorer" | Price: 578 | Qty: 0
  Matching: gender=false | age=false | qty>0=false
[checkInventory] Row 5:
  Gender: "girls" | Age: "4-6 years" | Code: "BG23" | Name: "Unicorn Magic" | Price: 599 | Qty: 4
  Matching: gender=false | age=false | qty>0=false

[checkInventory] 🎯 Total designs found: 2
[checkInventory] Designs:
  [0] BG21 - Princess Palace (₹549, qty: 5)
  [1] BG22 - Fairy Tale (₹578, qty: 2)
[checkInventory] ✅ SUCCESS - Returning: {"action":"check_inventory","success":true,"gender":"girls","age_range":"2-4 years","designs":[{"design_code":"BG21","design_name":"Princess Palace","price":549,"quantity":5},{"design_code":"BG22","design_name":"Fairy Tale","price":578,"quantity":2}],"request_id":"REQ-1714838535123-abc456def","timestamp":"2024-05-04T14:32:15.123Z"}
```

### What This Shows
✅ Both designs matched  
✅ Correct normalization (girl → girls, 3 → 2-4 years)  
✅ Inventory lookup successful  
✅ Response ready for bot to display

---

## Example 2: Failed check_inventory - Invalid Gender

### Scenario
Bot receives: "It's for my...uh...not sure" (bot couldn't extract gender)

### Complete Log Output
```
═══════════════════════════════════════════════
[2024-05-04T14:35:42.456Z] REQUEST_ID: REQ-1714838542456-xyz789abc
[doGet] ⬇️  INCOMING GET REQUEST
Full request object: {"action":"check_inventory","gender":"","age_range":"4"}
[doGet] Extracted parameters:
  • action: check_inventory
  • gender: 
  • age_range: 4
[doGet] ✅ Action recognized: check_inventory
[doGet] 📞 Calling checkInventory function...

[checkInventory] 🔍 Starting inventory check | Request: REQ-1714838542456-xyz789abc
[checkInventory] Raw inputs:
  • gender (raw): ""
  • age_range (raw): "4"
[checkInventory] Normalization results:
  • gender: "" → ""
  • age_range: "4" → "4-6 years"
[checkInventory] ❌ VALIDATION FAILED: Invalid gender
[checkInventory] Accepted values: boy, boys, girl, girls
[checkInventory] Received: ""
[checkInventory] ✅ SUCCESS - Returning: {"action":"check_inventory","success":false,"error":"Invalid gender. Use boy/boys/girl/girls. Received: ","request_id":"REQ-1714838542456-xyz789abc"}
```

### What This Shows
❌ Gender is empty (failed to extract)  
✅ Function properly rejected invalid input  
✅ Error message sent to bot

---

## Example 3: Failed check_inventory - Invalid Age

### Scenario
Bot receives: "It's for my son who's 1 year old" (age outside range 2-6)

### Complete Log Output
```
═══════════════════════════════════════════════
[2024-05-04T14:37:20.789Z] REQUEST_ID: REQ-1714838640789-def123ghi
[doGet] ⬇️  INCOMING GET REQUEST
Full request object: {"action":"check_inventory","gender":"boy","age_range":"1"}
[doGet] Extracted parameters:
  • action: check_inventory
  • gender: boy
  • age_range: 1
[doGet] ✅ Action recognized: check_inventory
[doGet] 📞 Calling checkInventory function...

[checkInventory] 🔍 Starting inventory check | Request: REQ-1714838640789-def123ghi
[checkInventory] Raw inputs:
  • gender (raw): "boy"
  • age_range (raw): "1"
[checkInventory] Normalization results:
  • gender: "boy" → "boys"
  • age_range: "1" → ""
[checkInventory] ❌ VALIDATION FAILED: Invalid age
[checkInventory] Accepted ages: 2, 3, 4, 5, 6 (or ranges 2-4, 4-6)
[checkInventory] Received: "1"
[checkInventory] ✅ SUCCESS - Returning: {"action":"check_inventory","success":false,"error":"Invalid age. Supported ages 2-6. Received: 1","request_id":"REQ-1714838640789-def123ghi"}
```

### What This Shows
✅ Gender normalized correctly (boy → boys)  
❌ Age failed normalization (1 is outside 2-6 range)  
✅ Function rejected and informed bot

---

## Example 4: Successful create_order Request

### Scenario
Customer confirms order for 2x Princess Palace

### Complete Log Output
```
═══════════════════════════════════════════════
[2024-05-04T14:45:10.234Z] REQUEST_ID: REQ-1714838710234-jkl456mno
[doPost] ⬇️  INCOMING POST REQUEST
Raw POST body: {"action":"create_order","name":"Priya Singh","phone":"9876543210","design_code":"BG21","quantity":"2","price_per_piece":"549","address":"123 Main St, Apt 4B, Mumbai","city":"Mumbai","pincode":"400001"}
[doPost] Parsed JSON body: {"action":"create_order","name":"Priya Singh","phone":"9876543210","design_code":"BG21","quantity":"2","price_per_piece":"549","address":"123 Main St, Apt 4B, Mumbai","city":"Mumbai","pincode":"400001"}
[doPost] Extracted parameters:
  • action: create_order
  • name: Priya Singh
  • phone: 9876543210
  • design_code: BG21
  • quantity: 2
  • price_per_piece: 549
  • address: 123 Main St, Apt 4B, Mumbai
  • city: Mumbai
  • pincode: 400001
[doPost] ✅ Action recognized: create_order
[doPost] 📞 Calling createOrder function...

[createOrder] 📝 Starting order creation | Request: REQ-1714838710234-jkl456mno
[createOrder] Incoming data: {"action":"create_order","name":"Priya Singh","phone":"9876543210","design_code":"BG21","quantity":"2","price_per_piece":"549","address":"123 Main St, Apt 4B, Mumbai","city":"Mumbai","pincode":"400001"}
[createOrder] ✅ Spreadsheet loaded
[createOrder] ✅ All required sheets found
[createOrder] 📋 Parsed fields:
  • name: "Priya Singh"
  • phone: "9876543210"
  • design_code: "BG21"
  • quantity: 2
  • price_per_piece: 549
  • address: "123 Main St, Apt 4B, Mumbai"
  • city: "Mumbai"
  • pincode: "400001"
[createOrder] 🔍 Validating fields...
[createOrder] ✅ name: OK
[createOrder] ✅ phone: OK
[createOrder] ✅ design_code: OK
[createOrder] ✅ quantity: OK (2)
[createOrder] ✅ address: OK
[createOrder] ✅ city: OK
[createOrder] ✅ pincode: OK
[createOrder] ✅ All validation checks passed
[createOrder] 🔎 Looking up design code in inventory...
[createOrder] Inventory header: ["Gender","Age","Design Code","Design Name","Price","Quantity"]
[createOrder] Inv row 1: code=BD21 name=Dino Dream price=549 qty=3
[createOrder] Inv row 2: code=BG21 name=Princess Palace price=549 qty=5
[createOrder] ✅ MATCH FOUND at row 2
[createOrder] Details: name=Princess Palace price=549 available=5
[createOrder] 📦 Checking stock...
[createOrder] ✅ Stock available
[createOrder] 💾 Writing order...
[createOrder] Order ID: ORD-1714838710234
[createOrder] Total: 2 × ₹549 = ₹1098
[createOrder] ✅ Order written to "Order detail" sheet
[createOrder] ✅ Shipping info written to "Shipping details" sheet
[createOrder] ✅ Inventory updated: 5 → 3
[createOrder] ✅ SUCCESS - Order created
[createOrder] Response: {"action":"create_order","success":true,"order_id":"ORD-1714838710234","design_code":"BG21","design_name":"Princess Palace","quantity":2,"price_per_piece":549,"total_price":1098,"remaining_quantity":3,"request_id":"REQ-1714838710234-jkl456mno","timestamp":"2024-05-04T14:45:10.234Z"}
```

### What This Shows
✅ All fields validated  
✅ Inventory lookup successful  
✅ Stock available (5 ≥ 2)  
✅ Order written to both sheets  
✅ Inventory decremented (5 → 3)  
✅ Order ID generated (ORD-1714838710234)

---

## Example 5: Failed create_order - Insufficient Stock

### Scenario
Customer wants 10 units but only 3 available

### Complete Log Output
```
═══════════════════════════════════════════════
[2024-05-04T14:52:05.567Z] REQUEST_ID: REQ-1714838725567-pqr789stu
[doPost] ⬇️  INCOMING POST REQUEST
Raw POST body: {"action":"create_order","name":"John Doe","phone":"9988776655","design_code":"BG21","quantity":"10","price_per_piece":"549","address":"456 Oak Ave","city":"Delhi","pincode":"110001"}
[doPost] Extracted parameters:
  • action: create_order
  • quantity: 10
  • design_code: BG21
  ...

[createOrder] 📝 Starting order creation | Request: REQ-1714838725567-pqr789stu
[createOrder] ✅ All validation checks passed
[createOrder] 🔎 Looking up design code in inventory...
[createOrder] Inv row 2: code=BG21 name=Princess Palace price=549 qty=3
[createOrder] ✅ MATCH FOUND at row 2
[createOrder] Details: name=Princess Palace price=549 available=3
[createOrder] 📦 Checking stock...
[createOrder] ❌ Insufficient stock
[createOrder] Available: 3 | Requested: 10
[createOrder] Response: {"action":"create_order","success":false,"error":"Requested quantity not available","available_quantity":3,"design_code":"BG21","design_name":"Princess Palace","request_id":"REQ-1714838725567-pqr789stu"}
```

### What This Shows
✅ All validations passed  
✅ Design found  
❌ Stock check failed (3 < 10)  
✅ Error response with actual available quantity

---

## Example 6: Failed create_order - Missing Field

### Scenario
Bot sends order without customer name

### Complete Log Output
```
═══════════════════════════════════════════════
[2024-05-04T14:55:30.890Z] REQUEST_ID: REQ-1714838730890-vwx012yza
[doPost] ⬇️  INCOMING POST REQUEST
Raw POST body: {"action":"create_order","name":"","phone":"9988776655","design_code":"BG21","quantity":"2","price_per_piece":"549","address":"456 Oak Ave","city":"Delhi","pincode":"110001"}
[doPost] Extracted parameters:
  • action: create_order
  • name: 
  • phone: 9988776655
  ...

[createOrder] 📝 Starting order creation | Request: REQ-1714838730890-vwx012yza
[createOrder] 📋 Parsed fields:
  • name: ""
  ...
[createOrder] 🔍 Validating fields...
[createOrder] ❌ VALIDATION FAILED: name is empty
[createOrder] Response: {"action":"create_order","success":false,"error":"Name is required","request_id":"REQ-1714838730890-vwx012yza"}
```

### What This Shows
❌ Name field is empty  
✅ Function caught it during validation  
✅ Early exit before attempting database write

---

## Quick Reference: Log Indicators

### Success Indicators ✅
- `✅ All validation checks passed`
- `✅ Stock available`
- `✅ SUCCESS - Order created`
- `✅ MATCHED - Added to designs array`
- `🎯 Total designs found: [number > 0]`

### Failure Indicators ❌
- `❌ VALIDATION FAILED:`
- `❌ Design code NOT found:`
- `❌ Insufficient stock`
- `🎯 Total designs found: 0`
- `error:"Invalid..."`

### Performance Indicators ⏱️
- Look for timestamps to see how long operations take
- Check REQUEST_ID to correlate logs to specific requests
- Multiple row checks indicate large inventory sheet

---

## How to Use These Examples

1. **Match your logs** to these examples
2. **Identify the stage** where something goes wrong
3. **Reference the indicators** to understand what each log message means
4. **Use REQUEST_ID** to trace through your specific request
5. **Look for ✅/❌** to quickly spot success or failure

All of this information helps you debug issues with:
- MyOperator not sending the right parameters
- Google Sheet having wrong data
- Inventory quantities not updating
- Orders not being created
