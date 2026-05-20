# How to View Google Apps Script Logs

## Method 1: View Logs Directly in Google Apps Script Editor

### Step 1: Open Your Apps Script Project
1. Go to [script.google.com](https://script.google.com)
2. Find and click on your project (the one deployed for MyOperator)

### Step 2: Access the Logs
1. In the top menu, click **View**
2. Select **Logs** (or press `Ctrl + Enter` / `Cmd + Enter`)

A panel will open at the bottom showing recent logs.

### Step 3: Read the Logs
The logs will appear with timestamps and request information:

```
[2024-05-04 14:32:15] REQUEST_ID: REQ-1714838535622-abc123def
[doGet] ⬇️  INCOMING GET REQUEST
Full request object: {"action":"check_inventory","gender":"girl","age_range":"4"}
[doGet] Extracted parameters:
  • action: check_inventory
  • gender: girl
  • age_range: 4
[doGet] ✅ Action recognized: check_inventory
[doGet] 📞 Calling checkInventory function...
═══════════════════════════════════════════════
[checkInventory] 🔍 Starting inventory check | Request: REQ-1714838535622-abc123def
[checkInventory] Raw inputs:
  • gender (raw): "girl"
  • age_range (raw): "4"
[checkInventory] Normalization results:
  • gender: "girl" → "girls"
  • age_range: "4" → "4-6 years"
[checkInventory] ✅ Validation passed
[checkInventory] ✅ Spreadsheet loaded
[checkInventory] ✅ Sheet "Inventory" found
[checkInventory] 📊 Sheet contains 5 total rows (including header)
[checkInventory] Header row: ["Gender","Age","Design Code","Design Name","Price","Quantity"]
[checkInventory] Row 1:
  Gender: "girls" | Age: "4-6 years" | Code: "BG21" | Name: "Princess Palace" | Price: 549 | Qty: 5
  Matching: gender=true | age=true | qty>0=true
  ✅ MATCHED - Added to designs array
[checkInventory] 🎯 Total designs found: 1
[checkInventory] Designs:
  [0] BG21 - Princess Palace (₹549, qty: 5)
[checkInventory] ✅ SUCCESS - Returning: {"action":"check_inventory","success":true,"gender":"girls","age_range":"4-6 years","designs":[{"design_code":"BG21","design_name":"Princess Palace","price":549,"quantity":5}],"request_id":"REQ-1714838535622-abc123def","timestamp":"2024-05-04T14:32:15.123Z"}
```

---

## Method 2: Filter Logs by Timestamp or Content

### Using the Search Box in Logs Panel
1. Open Logs (View → Logs)
2. Use the search box at the top of the logs panel to filter

### Search Examples
- Search for `REQUEST_ID:` to find specific requests
- Search for `❌ ERROR` to find errors only
- Search for `check_inventory` to see only inventory check requests
- Search for `create_order` to see only order creation requests

---

## Method 3: Using the Execution Log

### Step 1: Run a Test
1. Create a test function or manually trigger the script
2. Or wait for a request from MyOperator to execute the script

### Step 2: View Execution Details
1. In Apps Script editor, look for the **Executions** tab (left sidebar)
2. Click on any recent execution
3. It will show:
   - Execution time
   - Status (successful, error, timeout)
   - Duration
   - Log output
   - Any errors encountered

---

## Understanding the Log Format

### Log Structure
```
[TIMESTAMP] REQUEST_ID: REQ-[timestamp]-[random]
[Function] Icon Message
Details about what's happening
```

### Icons Used
- ⬇️ = Incoming request
- ✅ = Success / Passed validation
- ❌ = Error / Failed validation
- 🔍 = Starting process
- 📝 = Creating/writing data
- 📋 = Parsing/extracting data
- 🔎 = Searching/looking up data
- 📊 = Data count/statistics
- 📦 = Checking inventory/stock
- 💾 = Writing to database
- 🎯 = Result/outcome
- 📞 = Calling a function
- ⚠️ = Warning/no data found

### Log Levels
1. **Information** (⬇️ ✅ 📝) - Normal operations
2. **Debug** (🔍 📋 🔎) - Detailed process information
3. **Error** (❌) - Issues that prevented execution
4. **Summary** (🎯) - Final result

---

## Debugging Common Issues

### Issue: Function not being called
**Look for:** `[doGet] ❌ Unknown action:` or `[doPost] ❌ Unknown action:`
- Check the action name matches exactly

### Issue: Validation failing
**Look for:** `❌ VALIDATION FAILED:`
- Check the log message to see which field failed
- Example: `gender: "boy" → ""` means normalization failed

### Issue: Design not found
**Look for:** `❌ Design code NOT found:`
- Check if the design_code is correct
- Verify the inventory sheet has the code in column C

### Issue: Insufficient stock
**Look for:** `❌ Insufficient stock`
- Message shows available vs. requested quantity
- Check the inventory sheet quantity column

### Issue: Sheet not found
**Look for:** `Sheet 'X' not found`
- Verify sheet names in Google Sheet exactly match:
  - "Inventory"
  - "Order detail"
  - "Shipping details"

---

## Tracing a Complete Request

### Each request has a unique REQUEST_ID
All logs for a single request share the same REQUEST_ID, making it easy to trace:

```
REQUEST_ID: REQ-1714838535622-abc123def
├─ [doGet] Request received
├─ [checkInventory] Processing started
├─ [checkInventory] Validation
├─ [checkInventory] Database lookup
├─ [checkInventory] Results found
└─ [checkInventory] Success response sent
```

**How to trace:**
1. Find the REQUEST_ID at the start of a request
2. Search for that same REQUEST_ID in the logs
3. All related logs will appear together

---

## Real-Time Monitoring During Testing

### Step 1: Open Logs Panel
- View → Logs

### Step 2: Make a Request from MyOperator Bot
1. Go to your MyOperator bot
2. Send a message (e.g., "My daughter is 4 years old")
3. Watch the logs update in real-time

### Step 3: Analyze Results
The log will show:
- What request was received
- How it was processed
- What results were returned
- Any errors encountered

---

## Accessing Logs Programmatically (Advanced)

### View Deployment Logs
1. Click **Deployments** (top right, looks like a clock icon)
2. Select your active deployment
3. View recent executions with detailed logs

---

## Troubleshooting the Logs Themselves

### Logs not appearing?
- Make sure the script was actually executed
- Check if your project is deployed as a web app
- Verify you have Editor access to the project

### Can't see specific logs?
- Logs expire after ~1 week
- Scroll up in the logs panel to see older logs
- Use the Executions tab for historical records

### Too many logs to read?
- Use search/filter to narrow down
- Look for REQUEST_ID to trace a single request
- Search for ❌ to see only errors

---

## Example: Tracing a Problematic Request

### Scenario: Bot says "Design not found"

**Steps to debug:**
1. Open Logs and search for `create_order`
2. Find the REQUEST_ID
3. Look for the design_code value being searched:
   ```
   [createOrder] 🔎 Looking up design code in inventory...
   [createOrder] Inv row 1: code=BG21 name=Princess Palace...
   ```
4. Search inventory sheet for that code
5. If not found, add it to the sheet

---

## Summary Commands

| Task | Steps |
|------|-------|
| **View logs** | View → Logs |
| **See recent executions** | Executions tab (left) |
| **Search logs** | Use search box in Logs panel |
| **Find specific request** | Search for REQUEST_ID |
| **Trace a request** | Find REQUEST_ID at start, search for same ID |
| **See errors only** | Search for `❌` |
| **Monitor real-time** | Keep Logs panel open, send request |
| **Export logs** | Click copy button in Executions |
