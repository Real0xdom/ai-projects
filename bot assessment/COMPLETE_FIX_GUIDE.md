# Complete Fix Guide - Intermittent Failures

## ✅ FIXES ALREADY APPLIED:

1. **app_script.js** - Added `SpreadsheetApp.flush()` after inventory update
   - This prevents stale cache from showing "out of stock" when stock is available
   
2. **prompt.yaml STAGE 4** - Added variable existence check
   - Before asking for a field, checks if it already exists
   - Prevents asking for address twice
   - Ensures variable state is preserved
   
3. **prompt.yaml STAGE 5** - Improved response handling
   - Better error message consistency
   - Always shows success or failure, never raw errors
   - Uses customer name in message

---

## 🔧 MANUAL FIXES REQUIRED IN MYOPERATOR:

### Fix 1: Function Body - Quantity Type Mismatch ⚠️ CRITICAL

**Go to:** Create Order Function → Body

**Current (WRONG):**
```json
{
  "city": "{{function.city}}",
  "name": "{{contact.name}}",
  "phone": "{{contact.phone_number}}",
  "action": "create_order",
  "address": "{{contact.custom_fields.location}}",
  "pincode": "{{function.pincode}}",
  "quantity": "{{function.quantity}}",
  "design_code": "{{function.design_code}}"
}
```

**CORRECTED (COPY THIS):**
```json
{
  "action": "create_order",
  "name": "{{function.customer_name}}",
  "phone": "{{function.whatsapp_number}}",
  "design_code": "{{function.design_code}}",
  "quantity": {{function.quantity}},
  "address": "{{function.address}}",
  "city": "{{function.city}}",
  "pincode": "{{function.pincode}}"
}
```

**Changes Made:**
- ✅ Changed `"quantity": "{{function.quantity}}"` to `"quantity": {{function.quantity}}` (removed quotes)
- ✅ Changed `{{contact.name}}` to `{{function.customer_name}}` (correct custom variable)
- ✅ Changed `{{contact.phone_number}}` to `{{function.whatsapp_number}}` (correct custom variable)
- ✅ Changed `{{contact.custom_fields.location}}` to `{{function.address}}` (correct custom variable)
- ✅ Reordered for clarity

---

### Fix 2: Custom Variables - Ensure All Required ⚠️ IMPORTANT

**Go to:** Create Order Function → Custom Variables

**Verify these variables exist with `required: yes`:**

- ✅ `customer_name` - Required: YES - Collect customer's name
- ✅ `whatsapp_number` - Required: YES - Collect phone number (digits only)
- ✅ `address` - Required: YES - Collect delivery address
- ✅ `city` - Required: YES - Collect city
- ✅ `pincode` - Required: YES - Collect 6-digit pincode
- ✅ `quantity` - Required: YES - Store quantity ordered
- ✅ `design_code` - Required: YES - Store design code from check_inventory

All should show **Required: YES** (toggle enabled)

---

## 📋 Expected Behavior After Fixes:

### Scenario 1: Create Order → Success
```
Order 1: Girl/3 years → Create order with quantity 2
Bot: "Your order is confirmed! 🎉 Our team will reach out shortly..."

Order 2 (immediately after): Girl/3 years → Check inventory
Bot: Shows available quantity as 3 (was 5, minus 2 from previous order)
```

✅ **FIXED:** No more "out of stock" errors for existing stock

---

### Scenario 2: Re-Asking for Fields
```
Bot: "What name should I register this order under?"
User: "Pranav"
Bot: Got it, Pranav! 👍

Bot: "Please share your delivery address..."
User: "123, Street, City"
Bot: "Address noted! 👍"

Bot: "Which city..."
User: "Kothrud"
Bot: "Got it! 👍"

Bot: "And the pincode..."
User: "311038"
Bot: (Does NOT ask for address again)
```

✅ **FIXED:** Variables are now preserved across messages

---

### Scenario 3: Quantity Type
```
Function receives: "quantity": 2  (number, not string)
App script: Number(2) = 2 ✓ Works correctly
```

✅ **FIXED:** Quantity sent as proper number type

---

## 🧪 Testing Checklist After Applying Fixes:

1. **Test Inventory Cache Fix:**
   - [ ] Create order for Boy/3 years with quantity 2
   - [ ] Wait 2 seconds
   - [ ] Create another order for Boy/3 years
   - [ ] Verify it shows correct remaining quantity (not stale data)

2. **Test Variable Preservation:**
   - [ ] Go through full order flow
   - [ ] Note if address is asked exactly once
   - [ ] Note if any field is asked twice
   - [ ] Result: Each field should be asked exactly once

3. **Test Response Handling:**
   - [ ] Complete an order
   - [ ] Verify bot shows "Your order is confirmed" message
   - [ ] Check that order appears in sheets
   - [ ] Result: Message matches outcome (success or failure)

4. **Test Quick Select Format:**
   - [ ] Provide gender and age
   - [ ] Verify list shows with numbers
   - [ ] Verify quantities are shown correctly
   - [ ] Result: Consistent format every time

5. **Test Error Recovery:**
   - [ ] Create order that fails (invalid data)
   - [ ] Verify friendly error message shown
   - [ ] Verify order data is visible in error message
   - [ ] Result: User can identify what went wrong

---

## 🔍 Debugging If Issues Persist:

### If still getting "out of stock" errors:
1. Check app_script logs for `🔄 Data flushed` message
2. If missing, flush wasn't called → inventory update might have failed
3. Check inventory sheet manually for actual quantity

### If fields are asked multiple times:
1. Check MyOperator variable settings
2. Verify `required: yes` is enabled for all 7 variables
3. Check if your custom prompt is overriding the stage flow

### If quick select doesn't show:
1. Check if check_inventory is being called multiple times
2. Verify the API response includes the designs array
3. Check if prompt is properly parsing the response

### If order says failed but was created:
1. Verify function body is using correct variable names
2. Check app_script returns `success: true` with no error field
3. Verify response completes (not truncated by timeout)

---

## 📝 Summary of Changes:

| Issue | Root Cause | Fix Location | Status |
|-------|-----------|--------------|--------|
| Inventory shows stale data | No cache refresh | app_script.js | ✅ DONE |
| Address asked twice | Variables not preserved | prompt.yaml STAGE 4 | ✅ DONE |
| Success/failure message mismatch | Poor response handling | prompt.yaml STAGE 5 | ✅ DONE |
| Quantity type error | Sent as string with quotes | MyOperator Function Body | ⚠️ MANUAL |
| Wrong variables used | System vars instead of custom | MyOperator Function Body | ⚠️ MANUAL |
| Missing custom variables | Not created in MyOperator | MyOperator UI | ⚠️ VERIFY |

---

## Next Steps:

1. **URGENT:** Update the Function Body with the corrected JSON
2. **URGENT:** Verify all custom variables are marked `required: yes`
3. Test the scenarios above
4. Monitor logs for `🔄 Data flushed` confirmation
5. Report back if any issues persist

