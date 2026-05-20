const SHEET_ID = '1uj00ZNPuQ2-ZXCyHYzS-uaq3yn9qzbv0_5TQLK0qtgI';

// Generate unique request ID for tracing
function generateRequestId() {
  return 'REQ-' + Date.now() + '-' + Math.random().toString(36).substr(2, 9);
}

function doGet(e) {
  const requestId = generateRequestId();
  const timestamp = new Date().toISOString();
  
  try {
    Logger.log('═══════════════════════════════════════════════');
    Logger.log('[' + timestamp + '] REQUEST_ID: ' + requestId);
    Logger.log('[doGet] ⬇️  INCOMING GET REQUEST');
    Logger.log('Full request object: ' + JSON.stringify(e.parameter));
    
    const action = safeString(e && e.parameter && e.parameter.action);
    const gender = e.parameter.gender;
    const ageRange = e.parameter.age_range;
    
    Logger.log('[doGet] Extracted parameters:');
    Logger.log('  • action: ' + action);
    Logger.log('  • gender: ' + gender);
    Logger.log('  • age_range: ' + ageRange);

    if (action === 'check_inventory') {
      Logger.log('[doGet] ✅ Action recognized: check_inventory');
      Logger.log('[doGet] 📞 Calling checkInventory function...');
      return checkInventory(gender, ageRange, requestId);
    }

    Logger.log('[doGet] ❌ Unknown action: ' + action);
    return respond({ action, success: false, error: 'Unknown action' });
  } catch (err) {
    Logger.log('[doGet] ❌ ERROR: ' + err.message);
    Logger.log('[doGet] Stack: ' + err.stack);
    return respond({ success: false, error: err.message });
  }
}

function doPost(e) {
  const requestId = generateRequestId();
  const timestamp = new Date().toISOString();
  
  try {
    Logger.log('═══════════════════════════════════════════════');
    Logger.log('[' + timestamp + '] REQUEST_ID: ' + requestId);
    Logger.log('[doPost] ⬇️  INCOMING POST REQUEST');
    
    const raw = e.postData.contents || '{}';
    Logger.log('[doPost] Raw POST body: ' + raw);
    
    const data = JSON.parse(raw);
    const action = safeString(data.action);
    
    Logger.log('[doPost] Parsed JSON body: ' + JSON.stringify(data));
    Logger.log('[doPost] Extracted parameters:');
    Logger.log('  • action: ' + action);
    Logger.log('  • name: ' + data.name);
    Logger.log('  • phone: ' + data.phone);
    Logger.log('  • design_code: ' + data.design_code);
    Logger.log('  • quantity: ' + data.quantity);
    Logger.log('  • price_per_piece: ' + data.price_per_piece);
    Logger.log('  • address: ' + data.address);
    Logger.log('  • city: ' + data.city);
    Logger.log('  • pincode: ' + data.pincode);

    if (action === 'create_order') {
      Logger.log('[doPost] ✅ Action recognized: create_order');
      Logger.log('[doPost] 📞 Calling createOrder function...');
      return createOrder(data, requestId);
    }

    Logger.log('[doPost] ❌ Unknown action: ' + action);
    return respond({ action, success: false, error: 'Unknown action' });
  } catch (err) {
    Logger.log('[doPost] ❌ ERROR: ' + err.message);
    Logger.log('[doPost] Stack: ' + err.stack);
    return respond({ success: false, error: err.message });
  }
}

function checkInventory(gender, age_range, requestId) {
  Logger.log('[checkInventory] 🔍 Starting inventory check | Request: ' + requestId);
  Logger.log('[checkInventory] Raw inputs:');
  Logger.log('  • gender (raw): "' + gender + '"');
  Logger.log('  • age_range (raw): "' + age_range + '"');

  const normalizedGender = normalizeGender(gender);
  const normalizedAgeRange = normalizeAgeRange(age_range);

  Logger.log('[checkInventory] Normalization results:');
  Logger.log('  • gender: "' + gender + '" → "' + normalizedGender + '"');
  Logger.log('  • age_range: "' + age_range + '" → "' + normalizedAgeRange + '"');

  if (!normalizedGender) {
    Logger.log('[checkInventory] ❌ VALIDATION FAILED: Invalid gender');
    Logger.log('[checkInventory] Accepted values: boy, boys, girl, girls');
    Logger.log('[checkInventory] Received: "' + gender + '"');
    return respond({
      action: 'check_inventory',
      success: false,
      error: 'Invalid gender. Use boy/boys/girl/girls. Received: ' + gender,
      request_id: requestId
    });
  }

  if (!normalizedAgeRange) {
    Logger.log('[checkInventory] ❌ VALIDATION FAILED: Invalid age');
    Logger.log('[checkInventory] Accepted ages: 2, 3, 4, 5, 6 (or ranges 2-4, 4-6)');
    Logger.log('[checkInventory] Received: "' + age_range + '"');
    return respond({
      action: 'check_inventory',
      success: false,
      error: 'Invalid age. Supported ages 2-6. Received: ' + age_range,
      request_id: requestId
    });
  }

  Logger.log('[checkInventory] ✅ Validation passed');
  
  try {
    const ss = SpreadsheetApp.openById(SHEET_ID);
    Logger.log('[checkInventory] ✅ Spreadsheet loaded');
    
    const sheet = ss.getSheetByName('Inventory');
    if (!sheet) throw new Error("Sheet 'Inventory' not found");
    Logger.log('[checkInventory] ✅ Sheet "Inventory" found');

    const rows = sheet.getDataRange().getValues();
    Logger.log('[checkInventory] 📊 Sheet contains ' + rows.length + ' total rows (including header)');
    Logger.log('[checkInventory] Header row: ' + JSON.stringify(rows[0]));

    const designs = [];

    for (let i = 1; i < rows.length; i++) {
      const row = rows[i];

      // Columns: Gender(0), Age(1), Design Code(2), Design Name(3), Price(4), Quantity(5)
      const g = safeString(row[0]);
      const a = safeString(row[1]);
      const design_code = String(row[2] || '').trim();
      const design_name = String(row[3] || '').trim();
      const price = Number(row[4]);
      const quantity = Number(row[5]);

      Logger.log('[checkInventory] Row ' + i + ':');
      Logger.log('  Gender: "' + g + '" | Age: "' + a + '" | Code: "' + design_code + '" | Name: "' + design_name + '" | Price: ' + price + ' | Qty: ' + quantity);

      const genderMatch = (g === normalizedGender);
      const ageMatch = (a === normalizedAgeRange);
      const qtyMatch = (quantity > 0);
      
      Logger.log('  Matching: gender=' + genderMatch + ' | age=' + ageMatch + ' | qty>0=' + qtyMatch);

      if (genderMatch && ageMatch && qtyMatch) {
        designs.push({ design_code, design_name, price, quantity });
        Logger.log('  ✅ MATCHED - Added to designs array');
      }
    }

    Logger.log('[checkInventory] 🎯 Total designs found: ' + designs.length);
    
    if (designs.length === 0) {
      Logger.log('[checkInventory] ⚠️  No designs found for ' + normalizedGender + ' / ' + normalizedAgeRange);
    } else {
      Logger.log('[checkInventory] Designs:');
      for (let i = 0; i < designs.length; i++) {
        Logger.log('  [' + i + '] ' + designs[i].design_code + ' - ' + designs[i].design_name + ' (₹' + designs[i].price + ', qty: ' + designs[i].quantity + ')');
      }
    }

    const result = {
      action: 'check_inventory',
      success: true,
      gender: normalizedGender,
      age_range: normalizedAgeRange,
      designs,
      request_id: requestId,
      timestamp: new Date().toISOString()
    };
    
    Logger.log('[checkInventory] ✅ SUCCESS - Returning: ' + JSON.stringify(result));
    return respond(result);
  } catch (err) {
    Logger.log('[checkInventory] ❌ ERROR in execution: ' + err.message);
    Logger.log('[checkInventory] Stack: ' + err.stack);
    return respond({
      action: 'check_inventory',
      success: false,
      error: err.message,
      request_id: requestId
    });
  }
}

function createOrder(data, requestId) {
  Logger.log('[createOrder] 📝 Starting order creation | Request: ' + requestId);
  Logger.log('[createOrder] Incoming data: ' + JSON.stringify(data));

  try {
    const ss = SpreadsheetApp.openById(SHEET_ID);
    Logger.log('[createOrder] ✅ Spreadsheet loaded');
    
    const orderSheet = ss.getSheetByName('Order detail');
    const shippingSheet = ss.getSheetByName('Shipping details');
    const inv = ss.getSheetByName('Inventory');

    if (!orderSheet) throw new Error("Sheet 'Order detail' not found");
    if (!shippingSheet) throw new Error("Sheet 'Shipping details' not found");
    if (!inv) throw new Error("Sheet 'Inventory' not found");
    
    Logger.log('[createOrder] ✅ All required sheets found');

    const designCode = String(data.design_code || '').trim().toUpperCase();
    const quantity = Number(data.quantity);
    const customerName = String(data.name || '').trim();
    const phone = String(data.phone || '').trim();
    const address = String(data.address || '').trim();

    Logger.log('[createOrder] 📋 Parsed fields:');
    Logger.log('  • name: "' + customerName + '"');
    Logger.log('  • phone: "' + phone + '"');
    Logger.log('  • design_code: "' + designCode + '"');
    Logger.log('  • quantity: ' + quantity);
    Logger.log('  • address: "' + address + '"');
    Logger.log('  • pincode: "' + pincode + '"');
    Logger.log('[createOrder] 📌 Note: Price will be fetched from inventory based on design code');

    // Validation
    Logger.log('[createOrder] 🔍 Validating fields...');
    
    if (!customerName) {
      Logger.log('[createOrder] ❌ VALIDATION FAILED: name is empty');
      return respond({ 
        action: 'create_order', 
        success: false, 
        error: 'Name is required',
        request_id: requestId
      });
    }
    Logger.log('[createOrder] ✅ name: OK');
    
    if (!phone) {
      Logger.log('[createOrder] ❌ VALIDATION FAILED: phone is empty');
      return respond({ 
        action: 'create_order', 
        success: false, 
        error: 'Phone is required',
        request_id: requestId
      });
    }
    Logger.log('[createOrder] ✅ phone: OK');
    
    if (!designCode) {
      Logger.log('[createOrder] ❌ VALIDATION FAILED: design_code is empty');
      return respond({ 
        action: 'create_order', 
        success: false, 
        error: 'Design code is required',
        request_id: requestId
      });
    }
    Logger.log('[createOrder] ✅ design_code: OK');
    
    if (!quantity || quantity < 1) {
      Logger.log('[createOrder] ❌ VALIDATION FAILED: quantity invalid (value=' + quantity + ')');
      return respond({ 
        action: 'create_order', 
        success: false, 
        error: 'Quantity must be at least 1',
        request_id: requestId
      });
    }
    Logger.log('[createOrder] ✅ quantity: OK (' + quantity + ')');
    
    if (!address) {
      Logger.log('[createOrder] ❌ VALIDATION FAILED: address is empty');
      return respond({ 
        action: 'create_order', 
        success: false, 
        error: 'Address is required',
        request_id: requestId
      });
    }
    Logger.log('[createOrder] ✅ address: OK');
    
    Logger.log('[createOrder] ✅ All validation checks passed');

    // Lookup in inventory
    Logger.log('[createOrder] 🔎 Looking up design code in inventory...');
    const invData = inv.getDataRange().getValues();
    Logger.log('[createOrder] Inventory header: ' + JSON.stringify(invData[0]));

    let matchedRow = -1;
    let designName = '';
    let inventoryPrice = 0;
    let availableQty = 0;

    for (let i = 1; i < invData.length; i++) {
      const rowDesignCode = String(invData[i][2] || '').trim().toUpperCase();
      const rowDesignName = String(invData[i][3] || '').trim();
      const rowPrice = Number(invData[i][4]);
      const rowQty = Number(invData[i][5]);
      
      Logger.log('[createOrder] Inv row ' + i + ': code=' + rowDesignCode + 
                 ' name=' + rowDesignName + ' price=' + rowPrice + ' qty=' + rowQty);

      if (rowDesignCode === designCode) {
        Logger.log('[createOrder] ✅ MATCH FOUND at row ' + i);
        matchedRow = i + 1;
        designName = rowDesignName;
        inventoryPrice = rowPrice;
        availableQty = rowQty;
        Logger.log('[createOrder] Details: name=' + designName + 
                   ' price=' + inventoryPrice + ' available=' + availableQty);
        break;
      }
    }

    if (matchedRow === -1) {
      Logger.log('[createOrder] ❌ Design code NOT found: "' + designCode + '"');
      return respond({ 
        action: 'create_order', 
        success: false, 
        error: 'Invalid design code: ' + designCode,
        request_id: requestId
      });
    }

    Logger.log('[createOrder] 📦 Checking stock...');
    if (availableQty < quantity) {
      Logger.log('[createOrder] ❌ Insufficient stock');
      Logger.log('[createOrder] Available: ' + availableQty + ' | Requested: ' + quantity);
      return respond({
        action: 'create_order',
        success: false,
        error: 'Requested quantity not available',
        available_quantity: availableQty,
        design_code: designCode,
        design_name: designName,
        request_id: requestId
      });
    }
    Logger.log('[createOrder] ✅ Stock available');

    const total = quantity * inventoryPrice;
    const order_id = 'ORD-' + Date.now();
    
    Logger.log('[createOrder] 💾 Writing order...');
    Logger.log('[createOrder] Order ID: ' + order_id);
    Logger.log('[createOrder] Total: ' + quantity + ' × ₹' + inventoryPrice + ' = ₹' + total);

    orderSheet.appendRow([
      order_id, customerName, phone, designCode,
      designName, quantity, inventoryPrice, total, new Date()
    ]);
    Logger.log('[createOrder] ✅ Order written to "Order detail" sheet');

    shippingSheet.appendRow([
      order_id, customerName, phone,
      address, new Date()
    ]);
    Logger.log('[createOrder] ✅ Shipping info written to "Shipping details" sheet');

    const newQty = availableQty - quantity;
    inv.getRange(matchedRow, 6).setValue(newQty);
    Logger.log('[createOrder] ✅ Inventory updated: ' + availableQty + ' → ' + newQty);

    const result = {
      action: 'create_order',
      success: true,
      order_id,
      design_code: designCode,
      design_name: designName,
      quantity,
      price_per_piece: inventoryPrice,
      total_price: total,
      remaining_quantity: newQty,
      request_id: requestId,
      timestamp: new Date().toISOString()
    };
    
    Logger.log('[createOrder] ✅ SUCCESS - Order created');
    Logger.log('[createOrder] Response: ' + JSON.stringify(result));
    return respond(result);
    
  } catch (err) {
    Logger.log('[createOrder] ❌ ERROR: ' + err.message);
    Logger.log('[createOrder] Stack: ' + err.stack);
    return respond({
      action: 'create_order',
      success: false,
      error: err.message,
      request_id: requestId
    });
  }
}

function normalizeGender(value) {
  const v = safeString(value);
  if (!v) return '';

  const maleValues = ['boy', 'boys', 'male', 'male child', 'male kid',
                      'kid boy', 'for boy', 'for boys'];
  const femaleValues = ['girl', 'girls', 'female', 'female child', 'female kid',
                        'kid girl', 'for girl', 'for girls'];

  if (maleValues.indexOf(v) !== -1) return 'boys';
  if (femaleValues.indexOf(v) !== -1) return 'girls';
  return '';
}

function normalizeAgeRange(value) {
  const raw = safeString(value);
  if (!raw) return '';

  const cleaned = raw
    .replace(/years?/g, '')
    .replace(/yrs?/g, '')
    .replace(/to/g, '-')
    .replace(/\s+/g, '')
    .trim();

  if (cleaned === '2-4') return '2-4 years';
  if (cleaned === '4-6') return '4-6 years';

  const age = parseInt(raw, 10);
  if (!isNaN(age)) {
    if (age >= 2 && age <= 3) return '2-4 years'; // 2,3 → 2-4
    if (age >= 4 && age <= 6) return '4-6 years'; // 4,5,6 → 4-6  ← FIXED
  }

  return '';
}

function safeString(value) {
  return String(value == null ? '' : value).trim().toLowerCase();
}

function respond(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}