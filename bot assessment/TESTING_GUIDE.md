# Three Prompt Variations - Testing Guide

## The Problem
The original prompt had conflicting duplicate sections, causing the bot to ask for customer details during inventory check instead of just checking inventory first.

## Three Variations Created

### 1. **prompt_inventory_only.yaml** ✓ LIGHTWEIGHT
**Purpose:** Only checks inventory and shows designs  
**Use Case:** Test if bot can stay focused on JUST getting gender/age → check_inventory → show designs  
**What it does:**
- STAGE 0: Greet → Get gender & age
- STAGE 1: Call check_inventory
- STAGE 2: Show designs
- STAGE 3: STOP (hand off to another prompt for order)

**Best for:** Debugging why bot was asking for city/address during inventory  
**Testing approach:** Give it gender and age, see if it ONLY shows designs without asking for other info

---

### 2. **prompt_order_only.yaml** ✓ MODULAR
**Purpose:** Only handles order placement after design is selected  
**Use Case:** Test if bot can collect 6 fields cleanly one-by-one  
**What it does:**
- STAGE 1: Confirm quantity
- STAGE 2: Collect 6 details ONE field per message
- STAGE 3: Final confirmation
- STAGE 4: Call create_order
- STAGE 5: Show result

**Best for:** Verifying the order collection flow is deterministic  
**Testing approach:** Start at "How many would you like?" and check if bot collects name, phone, address, city, pincode step-by-step

---

### 3. **prompt_combined.yaml** ✓ FULL FLOW
**Purpose:** Complete end-to-end conversation  
**Use Case:** Test if the entire flow works when combined properly  
**What it does:**
- STAGE 0-7: Complete flow from greeting to order confirmation
- Includes all checks and validations
- Clear separation between inventory and order stages

**Best for:** Production use once variations work  
**Testing approach:** Run full conversation from "Hi" to order confirmation

---

## Testing Strategy

### Test 1: Inventory Only (Test what went wrong)
1. Use: **prompt_inventory_only.yaml**
2. Start with customer saying "Hi"
3. Say "Boy" when asked gender
4. Say "5" when asked age
5. **Expected:** Bot shows designs. Should NOT ask for city/address/pincode
6. **If it works:** Inventory prompt is good
7. **If it fails:** Something else is wrong

### Test 2: Order Only (Test order flow)
1. Use: **prompt_order_only.yaml**
2. Assume design already selected
3. Say "2" when asked quantity
4. Say "Yes" to confirm order
5. **Expected:** Bot asks for name, then phone, then address, then city, then pincode - ONE field per message
6. **If it works:** Order prompt is good
7. **If fails:** Check if bot tries to ask for multiple fields at once

### Test 3: Combined (Full flow)
1. Use: **prompt_combined.yaml**
2. Run complete conversation from greeting
3. **Expected:** Smooth flow through all 7 stages, no asking for irrelevant info at wrong time
4. **If works:** Use this for production

---

## Implementation Options

**Option A - Use Three Separate Prompts**
- Use inventory_only for design browsing
- Use order_only when customer wants to checkout
- Have MyOperator switch between them based on context

**Option B - Use Combined Prompt**
- Use prompt_combined.yaml for everything
- Single prompt, complete flow

**Option C - Start with Combined, Then Modularize**
- Test combined first to get working
- If it works, you're done
- If issues, switch to separate prompts to debug

---

## Key Differences from Original

### Original Problem Areas:
```
Bot asked: "Could you please share your city?" → WRONG at inventory stage
Bot asked: "delivery address and pincode to check inventory" → WRONG, not needed
Bot kept asking for same info twice → CONFUSION
```

### Fixed In New Versions:
✓ Inventory prompt: ONLY asks for gender/age  
✓ Order prompt: Asks for 6 details ONE at a time  
✓ Combined prompt: Clear STAGE separation prevents mixing  
✓ Each prompt has CRITICAL RULES section to prevent drift  

---

## Recommendation

1. **Start with Test 3 (Combined)**
   - If it works perfectly → Use prompt_combined.yaml
   - If it drifts → Move to Tests 1 & 2

2. **If Combined doesn't work:**
   - Test prompt_inventory_only.yaml first
   - If inventory works but order fails → Use separate prompts
   - If inventory fails → The issue is in stages 0-2

---

## Files Created

- `prompt_inventory_only.yaml` - Inventory check only
- `prompt_order_only.yaml` - Order creation only
- `prompt_combined.yaml` - Full end-to-end flow
- Original `prompt.yaml` - Keep for reference (has the duplicate issue)
