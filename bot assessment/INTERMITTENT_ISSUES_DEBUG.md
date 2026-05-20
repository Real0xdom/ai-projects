# Intermittent Failures - Root Cause Analysis

## Issues Found (In Order of Severity):

---

## 1. ⚠️ CRITICAL: Quantity Sent as String Instead of Number

**Location:** Function body you provided

**Current (WRONG):**
```json
"quantity": "{{function.quantity}}"
```

**Should Be:**
```json
"quantity": {{function.quantity}}
```

**Why It Fails:**
- When sent as string `"2"`, the app_script does: `Number("2")` ✓ works
- BUT if there's any whitespace or formatting issue, `Number(" 2 ")` might parse incorrectly
- More critically: If template system adds quotes, it becomes `"\"2\""` which fails

**Fix:** Remove the quotes around `{{function.quantity}}`

---

## 2. ⚠️ HIGH: No Data Refresh Between Reads

**Location:** `checkInventory()` and `createOrder()` functions

**Problem:**
```javascript
// In createOrder after writing an order:
inv.getRange(matchedRow, 6).setValue(newQty);  // ← Updates inventory

// In next check_inventory call:
const rows = sheet.getDataRange().getValues();  // ← Might get CACHED data
```

**Why It Fails:**
- Google Sheets caches data
- When you check inventory for a design right after creating an order, you might get the OLD quantity
- This causes: "We only have 1 in stock" even though you just reduced it from 2

**Evidence from Chat:**
- Conversation 2: Girl/3 years works in conversation 1 & 4, but fails in conversation 2 → Inventory cache issue

**Fix:** Force refresh after writing:

```javascript
// After writing order
inv.getRange(matchedRow, 6).setValue(newQty);

// Add this:
SpreadsheetApp.flush();  // ← Force sheet to sync

// Now next read will be fresh
const rows = sheet.getDataRange().getValues();
```

---

## 3. ⚠️ HIGH: Quantity Parsed as String, Not Number in Function Body

**Current Body Template:**
```json
"quantity": "{{function.quantity}}"
```

**What Gets Sent (example):**
```
"quantity": "2"
```

**Then in App Script:**
```javascript
const quantity = Number(data.quantity);  // ✓ converts "2" to 2
```

**Problem:** If MyOperator template system has issues with quote escaping, it could send:
- `"quantity": "\\"2\\""` ❌ Fails
- `"quantity": 2` ✓ Always works

---

## 4. ⚠️ MEDIUM: Prompt Not Preserving Variable State Across Messages

**Evidence from Conversation 3:**
```
User: 123, 23, abc, abcc  (address given)
Bot: "It seems I forgot to collect your delivery address..."
User: 123, 2nd, abc, abs  (address given AGAIN)
```

**Root Cause:** The bot's prompt context isn't keeping track that `{{function.address}}` was already set

**Why It Happens:**
- Custom variables in MyOperator are supposed to persist per conversation session
- But if the prompt asks "Can you confirm?" it might reset or lose the variable
- The variable IS being collected, but the prompt logic might be clearing it or asking again

**Fix:** Update prompt STAGE 4 to check if variable exists before asking:

Currently (problematic):
```
4c. "Please share your delivery address..."
    Wait. Extract: address
```

Should Be:
```
4c. Check if {{function.address}} already exists from earlier
    If YES → Skip, use existing value
    If NO → Ask: "Please share your delivery address..."
```

---

## 5. ⚠️ MEDIUM: Inconsistent Quick Select Format

**Evidence from Chats:**
- Sometimes shows:
  ```
  Here are the designs available:
  Which one catches your eye? (reply with the number)
  ```
  (No actual list shown)

- Sometimes shows:
  ```
  1. Dino Dream Ride - ₹549 (3 available)  
  2. Jungle Explorer Pals - ₹578 (4 available)
  ```

**Root Cause:** The prompt might be calling check_inventory TWICE:
- First call returns empty or fails → Shows generic message
- Second call succeeds → Shows the list

OR the API response is being truncated/incomplete

**Evidence:** Look at conversation 1 where it says:
```
Here are the designs available:
Which one catches your eye? (reply with the number)
Magical Unicorn 549  ← This is the NAME being extracted, not a list
```

**Fix:** Ensure only ONE check_inventory call per message, and always wait for complete response before sending list

---

## 6. ⚠️ MEDIUM: Order Success But Message Says Failed

**Evidence from Conversation 1:**
```
Order CREATED ✓ (visible in sheets)
Bot says: "I wasn't able to place the order right now. 🙏"
```

**Root Cause:** App script returns `success: true` but bot prompt doesn't handle it correctly

Possible reasons:
1. Response timeout - Script returns success but response arrives after delay
2. Response parsing error - Bot doesn't recognize `success: true` in response
3. Error field present - Response has both `success: true` AND `error: "..."` which confuses bot

**Evidence:** The bot is showing the FAILURE template:
```
"I wasn't able to place the order right now. 🙏
Our team will call you..."
```

But the order IS in the sheets.

**Fix:** 
- Check what app_script is actually returning
- Make sure response is ONLY success, not success + error
- Add timeout handling in prompt

---

## 7. ⚠️ LOW: Gender/Age Normalization Inconsistency

**Location:** `normalizeGender()` and `normalizeAgeRange()` functions

**Current Logic:**
```javascript
if (maleValues.indexOf(v) !== -1) return 'boys';
if (femaleValues.indexOf(v) !== -1) return 'girls';
```

**Problem:** Case-sensitive and must match EXACTLY

If user says: "BOY" or "Boy" it won't match "boy"

**Current Safe:** Uses `safeString()` which `.toLowerCase()` so "Boy" becomes "boy" ✓

But the matching list might be incomplete.

---

## Quick Fix Checklist:

- [ ] **URGENT:** Remove quotes from `"quantity": {{function.quantity}}` in function body
- [ ] **URGENT:** Add `SpreadsheetApp.flush();` after `inv.getRange().setValue()` in createOrder
- [ ] Add check in prompt STAGE 4 to preserve address variable
- [ ] Add response timeout handling in prompt
- [ ] Verify app_script returns ONLY success field (not success + error)
- [ ] Check if check_inventory is being called multiple times per message
- [ ] Check MyOperator logs for response truncation

---

## Testing After Fixes:

1. Create order with quantity 2
2. Check logs for `SpreadsheetApp.flush()` confirmation
3. Create another order immediately → should NOT show "out of stock" if stock available
4. Check full flow - address should not be asked twice
5. Verify bot shows success message when order succeeds
6. Monitor for quick select format consistency

