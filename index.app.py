<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>KISII SHINE CITY CLEANERS | Car & Carpet Booking</title>
  <!-- Font Awesome for icons -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
      font-family: 'Segoe UI', Roboto, system-ui, sans-serif;
    }

    body {
      background: linear-gradient(145:deg, #f6f9fc 0%, #e9f0f5 100%);
      min-height: 100:vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 2rem 1rem;
    }

    .main-container {
      max-width: 1100px;
      width: 100%;
      background: rgba(255, 255, 255, 0.8);
      backdrop-filter: blur(4px);
      border-radius: 2.5rem;
      box-shadow: 0 20px 40px rgba(0, 20, 30, 0.2), 0 6px 12px rgba(0, 0, 0, 0.05);
      padding: 2rem 2rem 2.5rem;
      border: 1px solid rgba(255, 255, 255, 0.6);
    }

    h1 {
      display: flex;
      align-items: center;
      gap: 0.75rem;
      font-weight: 600;
      font-size: 2.2rem;
      color: #0b3b4b;
      margin-bottom: 0.2rem;
      letter-spacing: -0.5px;
    }

    h1 i {
      color: #2a9d8f;
      font-size: 2.2rem;
    }

    .subhead {
      color: #2c5f6e;
      font-weight: 400;
      font-size: 1.1rem;
      margin-bottom: 2rem;
      border-left: 4px solid #2a9d8f;
      padding-left: 1rem;
      background: rgba(42, 157, 143, 0.05);
      border-radius: 0 12px 12px 0;
      line-height: 1.4;
      display: flex;
      flex-wrap: wrap;
      gap: 0.8rem 1.5rem;
      align-items: center;
    }

    .badge {
      background: #1e5f6b;
      color: white;
      font-size: 0.9rem;
      padding: 0.3rem 1rem;
      border-radius: 30px;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-weight: 500;
    }

    .badge i {
      font-size: 0.9rem;
    }

    .booking-grid {
      display: grid;
      grid-template-columns: 1fr 1.2fr;
      gap: 2rem;
      margin: 1.5rem 0 0.5rem;
    }

    /* ----- service panel (left) ----- */
    .services-panel {
      background: white;
      border-radius: 2rem;
      padding: 1.8rem 1.5rem;
      box-shadow: 0 10px 20px rgba(0, 30, 40, 0.08);
      border: 1px solid #d9e9f0;
    }

    .services-panel h2 {
      font-size: 1.5rem;
      font-weight: 600;
      color: #0b3b4b;
      display: flex;
      align-items: center;
      gap: 0.6rem;
      margin-bottom: 1.5rem;
      border-bottom: 2px dashed #bcd4dd;
      padding-bottom: 0.8rem;
    }

    .service-item {
      display: flex;
      align-items: center;
      gap: 1rem;
      margin-bottom: 1.2rem;
      background: #f3f9fc;
      padding: 0.8rem 1rem;
      border-radius: 1.5rem;
      transition: all 0.15s;
      border: 1px solid transparent;
    }

    .service-item:hover {
      border-color: #2a9d8f;
      background: #edf7f9;
    }

    .service-icon {
      width: 2.8rem;
      height: 2.8rem;
      background: #cbe7e5;
      border-radius: 1.2rem;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.5rem;
      color: #1e6b6b;
    }

    .service-info {
      flex: 1;
    }

    .service-title {
      font-weight: 700;
      font-size: 1.1rem;
      color: #0e4a5a;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .service-price {
      font-weight: 600;
      color: #1e5f6b;
      background: #d9efec;
      padding: 0.15rem 0.8rem;
      border-radius: 30px;
      font-size: 0.95rem;
    }

    .service-desc {
      font-size: 0.85rem;
      color: #406e7a;
      margin-top: 4px;
    }

    .carpet-weight-box {
      margin-top: 1rem;
      background: #e8f1f5;
      padding: 1rem 1.2rem;
      border-radius: 1.5rem;
      border-left: 4px solid #2a9d8f;
    }

    .carpet-weight-box label {
      font-weight: 600;
      color: #10505e;
      display: block;
      margin-bottom: 0.5rem;
      font-size: 0.95rem;
    }

    .carpet-weight-box label i {
      margin-right: 6px;
      color: #2a9d8f;
    }

    .weight-input-wrapper {
      display: flex;
      align-items: center;
      gap: 0.7rem;
    }

    .weight-input-wrapper input {
      width: 130px;
      padding: 0.75rem 1rem;
      border: 1px solid #b7d3dc;
      border-radius: 2rem;
      font-size: 1rem;
      font-weight: 500;
      background: white;
      transition: 0.1s;
    }

    .weight-input-wrapper input:focus {
      outline: none;
      border-color: #2a9d8f;
      box-shadow: 0 0 0 3px rgba(42, 157, 143, 0.2);
    }

    .weight-hint {
      font-size: 0.85rem;
      color: #226b77;
      background: #fff;
      padding: 0.2rem 0.8rem;
      border-radius: 30px;
      font-weight: 500;
      border: 1px dashed #2a9d8f;
    }

    .note {
      margin-top: 1.5rem;
      font-size: 0.9rem;
      color: #2d6b78;
      background: #e1f0f3;
      padding: 0.8rem 1rem;
      border-radius: 1rem;
      display: flex;
      gap: 0.7rem;
      align-items: flex-start;
    }

    .note i {
      color: #1e6b6b;
      margin-top: 2px;
    }

    /* ----- booking form (right) ----- */
    .booking-form-panel {
      background: white;
      border-radius: 2rem;
      padding: 1.8rem 2rem;
      box-shadow: 0 10px 20px rgba(0, 30, 40, 0.08);
      border: 1px solid #d9e9f0;
    }

    .booking-form-panel h2 {
      font-size: 1.5rem;
      font-weight: 600;
      color: #0b3b4b;
      display: flex;
      align-items: center;
      gap: 0.6rem;
      margin-bottom: 1.5rem;
      border-bottom: 2px dashed #bcd4dd;
      padding-bottom: 0.8rem;
    }

    .form-group {
      margin-bottom: 1.2rem;
    }

    .form-group label {
      display: block;
      font-weight: 600;
      color: #165f6b;
      margin-bottom: 0.35rem;
      font-size: 0.9rem;
      letter-spacing: 0.3px;
    }

    .form-group label i {
      width: 1.2rem;
      color: #2a9d8f;
    }

    .form-group input,
    .form-group select,
    .form-group textarea {
      width: 100%;
      padding: 0.8rem 1.1rem;
      border: 1px solid #cbdde5;
      border-radius: 1.5rem;
      font-size: 0.95rem;
      background: #f9fcfd;
      transition: 0.1s;
      font-family: inherit;
    }

    .form-group input:focus,
    .form-group select:focus,
    .form-group textarea:focus {
      outline: none;
      border-color: #2a9d8f;
      background: white;
      box-shadow: 0 0 0 3px rgba(42, 157, 143, 0.2);
    }

    .form-group textarea {
      resize: vertical;
      min-height: 70px;
    }

    .double-row {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 1rem;
    }

    .service-summary {
      background: #e3f2f2;
      border-radius: 1.5rem;
      padding: 1rem 1.5rem;
      margin: 1.5rem 0 1.2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-weight: 600;
      color: #0f4b57;
      border: 1px solid #b7dbd8;
    }

    .service-summary .total-price {
      font-size: 1.8rem;
      font-weight: 700;
      color: #1e6b6b;
      letter-spacing: -0.5px;
    }

    .btn-book {
      background: #1e6b6b;
      color: white;
      border: none;
      width: 100%;
      padding: 1rem 1.5rem;
      border-radius: 3rem;
      font-size: 1.2rem;
      font-weight: 700;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 0.8rem;
      cursor: pointer;
      transition: 0.15s;
      box-shadow: 0 8px 18px rgba(21, 95, 107, 0.3);
      letter-spacing: 0.3px;
      border: 1px solid #328a8a;
    }

    .btn-book:hover {
      background: #10505e;
      transform: scale(1.01);
      box-shadow: 0 12px 22px rgba(21, 95, 107, 0.4);
    }

    .btn-book i {
      font-size: 1.2rem;
    }

    /* notification / prompt area */
    .notification-area {
      margin-top: 1.5rem;
      padding: 1rem 1.5rem;
      border-radius: 1.5rem;
      background: #defff0;
      border: 2px solid #2a9d8f;
      color: #0b4b4b;
      display: none;
      align-items: center;
      gap: 1rem;
      animation: fadeIn 0.3s;
    }

    .notification-area.show {
      display: flex;
    }

    .notification-area i {
      font-size: 2rem;
      color: #1e7a6b;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(5px); }
      to { opacity: 1; transform: translateY(0); }
    }

    .footer-note {
      margin-top: 1.8rem;
      font-size: 0.85rem;
      color: #487e8b;
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 0.8rem;
      border-top: 1px solid #c2dae3;
      padding-top: 1.2rem;
    }

    /* responsive */
    @media (max-width: 850px) {
      .booking-grid {
        grid-template-columns: 1fr;
        gap: 1.5rem;
      }
      .main-container {
        padding: 1.5rem;
      }
      h1 {
        font-size: 1.8rem;
      }
    }

    @media (max-width: 550px) {
      .double-row {
        grid-template-columns: 1fr;
        gap: 0.8rem;
      }
      .main-container {
        padding: 1rem;
      }
      .service-summary {
        flex-direction: column;
        align-items: flex-start;
        gap: 0.5rem;
      }
      .service-summary .total-price {
        font-size: 1.6rem;
      }
    }
  </style>
</head>
<body>
  <div class="main-container">
    <h1>
      <i class="fas fa-spray-can"></i> KISII SHINE CITY CLEANERS
    </h1>
    <div class="subhead">
      <span><i class="fas fa-clock"></i> Open daily 6:00 AM – 9:00 PM</span>
      <span class="badge"><i class="fas fa-tag"></i> Car wash: 350 / 550</span>
      <span class="badge"><i class="fas fa-weight-hanging"></i> Carpet: 1200 over 20 kg</span>
    </div>

    <!-- booking grid -->
    <div class="booking-grid">
      <!-- LEFT: services and pricing -->
      <div class="services-panel">
        <h2><i class="fas fa-list-check"></i> Services & pricing</h2>

        <div class="service-item">
          <div class="service-icon"><i class="fas fa-car"></i></div>
          <div class="service-info">
            <div class="service-title">
              Ordinary wash <span class="service-price">350 KSh</span>
            </div>
            <div class="service-desc">Exterior rinse, soap, & basic dry</div>
          </div>
        </div>

        <div class="service-item">
          <div class="service-icon"><i class="fas fa-broom"></i></div>
          <div class="service-info">
            <div class="service-title">
              Vacuum wash <span class="service-price">550 KSh</span>
            </div>
            <div class="service-desc">Full exterior + interior vacuum</div>
          </div>
        </div>

        <div class="service-item">
          <div class="service-icon"><i class="fas fa-rug"></i></div>
          <div class="service-info">
            <div class="service-title">
              Carpet cleaning <span class="service-price" id="carpetPriceDisplay">1200 KSh / kg</span>
            </div>
            <div class="service-desc">Deep steam clean · price = 1200 per kg (over 20 kg)</div>
          </div>
        </div>

        <!-- carpet weight input -->
        <div class="carpet-weight-box">
          <label><i class="fas fa-weight-scale"></i> Carpet weight (kg)</label>
          <div class="weight-input-wrapper">
            <input type="number" id="carpetWeight" min="0" step="0.5" value="0" placeholder="e.g. 25">
            <span class="weight-hint">min 20 kg → 1200/kg</span>
          </div>
          <div style="font-size:0.85rem; margin-top:8px; color:#3c6f7a;">
            <i class="fas fa-info-circle"></i> Price = 1200 × weight (only if weight > 20 kg)
          </div>
        </div>

        <div class="note">
          <i class="fas fa-circle-info"></i>
          <span>Pick-up available. Tell us how you want your property handled in the booking form.</span>
        </div>
      </div>

      <!-- RIGHT: booking form -->
      <div class="booking-form-panel">
        <h2><i class="fas fa-calendar-check"></i> Book a service</h2>

        <form id="bookingForm">
          <!-- service selection -->
          <div class="form-group">
            <label><i class="fas fa-concierge-bell"></i> Select service</label>
            <select id="serviceType" required>
              <option value="ordinary">Ordinary car wash – 350 KSh</option>
              <option value="vacuum">Vacuum car wash – 550 KSh</option>
              <option value="carpet">Carpet cleaning – 1200 KSh per kg (if >20kg)</option>
            </select>
          </div>

          <!-- pickup & time -->
          <div class="double-row">
            <div class="form-group">
              <label><i class="fas fa-location-dot"></i> Pick-up location</label>
              <input type="text" id="pickupLocation" placeholder="e.g. 123 Main St" required>
            </div>
            <div class="form-group">
              <label><i class="fas fa-clock"></i> Preferred time (6am–9pm)</label>
              <input type="time" id="pickupTime" min="06:00" max="21:00" value="09:00" required>
            </div>
          </div>

          <!-- client details -->
          <div class="double-row">
            <div class="form-group">
              <label><i class="fas fa-user"></i> Full name</label>
              <input type="text" id="clientName" placeholder="John Doe" required>
            </div>
            <div class="form-group">
              <label><i class="fas fa-phone"></i> Phone number</label>
              <input type="tel" id="clientPhone" placeholder="0712 345 678" required>
            </div>
          </div>

          <!-- special instructions -->
          <div class="form-group">
            <label><i class="fas fa-pen-to-square"></i> How should we handle your property?</label>
            <textarea id="specialInstructions" placeholder="e.g. use gentle detergent, no harsh chemicals, handle carpet with care..."></textarea>
          </div>

          <!-- price summary -->
          <div class="service-summary">
            <span><i class="fas fa-calculator"></i> Total estimate</span>
            <span class="total-price" id="totalPrice">350 KSh</span>
          </div>

          <!-- book button -->
          <button type="submit" class="btn-book" id="bookBtn">
            <i class="fas fa-check-circle"></i> Confirm booking
          </button>
        </form>

        <!-- notification / prompt message (shown after booking) -->
        <div class="notification-area" id="notificationArea">
          <i class="fas fa-bell"></i>
          <div id="notificationMessage">
            <!-- dynamic message inserted here -->
          </div>
        </div>
      </div>
    </div>

    <div class="footer-note">
      <span><i class="fas fa-leaf"></i> Eco-friendly products available on request</span>
      <span><i class="fas fa-truck"></i> Pick-up & delivery within 5 km</span>
    </div>
  </div>

  <script>
    (function() {
      const serviceSelect = document.getElementById('serviceType');
      const carpetWeightInput = document.getElementById('carpetWeight');
      const totalPriceSpan = document.getElementById('totalPrice');
      const bookingForm = document.getElementById('bookingForm');
      const notificationArea = document.getElementById('notificationArea');
      const notificationMessage = document.getElementById('notificationMessage');
      const carpetPriceDisplay = document.getElementById('carpetPriceDisplay');

      function getCarpetWeight() {
        let val = parseFloat(carpetWeightInput.value);
        if (isNaN(val) || val < 0) return 0;
        return val;
      }

      function calculatePrice() {
        const service = serviceSelect.value;
        let total = 0;
        let carpetWeight = getCarpetWeight();

        if (service === 'ordinary') {
          total = 350;
        } else if (service === 'vacuum') {
          total = 550;
        } else if (service === 'carpet') {
          if (carpetWeight > 20) {
            total = carpetWeight * 1200;
          } else {
            total = 0;
          }
        }

        totalPriceSpan.textContent = total.toLocaleString() + ' KSh';

        if (service === 'carpet') {
          if (carpetWeight > 20) {
            carpetPriceDisplay.textContent = `1200 KSh/kg (${carpetWeight} kg)`;
          } else {
            carpetPriceDisplay.textContent = `1200 KSh/kg (need >20kg)`;
          }
        } else {
          carpetPriceDisplay.textContent = `1200 KSh / kg`;
        }

        return total;
      }

      function updatePrice() {
        calculatePrice();
      }

      serviceSelect.addEventListener('change', updatePrice);
      carpetWeightInput.addEventListener('input', updatePrice);

      updatePrice();

      bookingForm.addEventListener('submit', function(event) {
        event.preventDefault();

        const service = serviceSelect.value;
        const pickupLocation = document.getElementById('pickupLocation').value.trim();
        const pickupTime = document.getElementById('pickupTime').value;
        const clientName = document.getElementById('clientName').value.trim();
        const clientPhone = document.getElementById('clientPhone').value.trim();
        const instructions = document.getElementById('specialInstructions').value.trim() || 'No special instructions';
        const carpetWeight = getCarpetWeight();

        if (!pickupLocation || !clientName || !clientPhone) {
          alert('Please fill in all required fields.');
          return;
        }

        if (service === 'carpet' && carpetWeight <= 20) {
          alert('For carpet cleaning, weight must be over 20 kg (price = 1200 KSh per kg). Please adjust weight or choose another service.');
          return;
        }

        let totalPrice = 0;
        if (service === 'ordinary') totalPrice = 350;
        else if (service === 'vacuum') totalPrice = 550;
        else if (service === 'carpet') totalPrice = carpetWeight * 1200;

        let serviceDisplay = '';
        if (service === 'ordinary') serviceDisplay = 'Ordinary car wash (350 KSh)';
        else if (service === 'vacuum') serviceDisplay = 'Vacuum car wash (550 KSh)';
        else if (service === 'carpet') serviceDisplay = `Carpet cleaning (${carpetWeight} kg × 1200 = ${(carpetWeight * 1200).toLocaleString()} KSh)`;

        const nextStepMessage = `
          <strong><i class="fas fa-check-circle" style="color:#1e7a6b;"></i> Booking confirmed!</strong><br>
          <span style="font-size:0.95rem; display:block; margin-top:6px;">
            Thank you, ${clientName}. Your <strong>${serviceDisplay}</strong> has been scheduled.<br>
            <i class="fas fa-location-dot"></i> Pick-up: ${pickupLocation} at ${pickupTime}<br>
            <i class="fas fa-note-sticky"></i> Instructions: ${instructions}<br>
            <i class="fas fa-receipt"></i> Total: <strong>${totalPrice.toLocaleString()} KSh</strong><br>
            <span style="background:#1e6b6b; color:white; padding:0.2rem 0.8rem; border-radius:30px; display:inline-block; margin-top:10px;">
              <i class="fas fa-arrow-right"></i> Next step: Our team will call you within 15 minutes to confirm pickup.
            </span>
          </span>
        `;

        notificationMessage.innerHTML = nextStepMessage;
        notificationArea.classList.add('show');
        notificationArea.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      });
    })();
  </script>
</body>
</html>
