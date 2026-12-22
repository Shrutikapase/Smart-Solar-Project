document.addEventListener('DOMContentLoaded', () => {
    const calcForm = document.getElementById('calcForm');
    const resultsContent = document.getElementById('resultsContent');

    if (calcForm) {
        calcForm.addEventListener('submit', (e) => {
            e.preventDefault();
            
            // 1. Get Input Values
            const roofArea = parseFloat(document.getElementById('roofArea').value);
            const monthlyBill = parseFloat(document.getElementById('monthlyBill').value); // Now assumed in ₹
            
            // 2. Configuration & Conversion
            const conversionRate = 83; // 1 USD to INR
            const costPerKwUSD = 2500; 
            const subsidyRate = 0.30; // 30% Subsidy (PM-Surya Ghar Scheme)

            // 3. Basic Estimation Algorithm
            // If monthlyBill is in INR, we convert to USD for your existing logic, or adjust the math
            const recommendedKw = (monthlyBill / (15 * conversionRate)).toFixed(1); 
            
            const grossCostUSD = (recommendedKw * costPerKwUSD);
            const subsidyUSD = grossCostUSD * subsidyRate;
            const netCostUSD = grossCostUSD - subsidyUSD;
            const annualSavingsUSD = (monthlyBill / conversionRate) * 12;
            const lifetimeSavingsUSD = (annualSavingsUSD * 25) - netCostUSD;
            
            // Calculate Break-even (Years)
            const breakEven = (netCostUSD / annualSavingsUSD).toFixed(1);

            // 4. Convert Results to INR
            const grossCostINR = grossCostUSD * conversionRate;
            const subsidyINR = subsidyUSD * conversionRate;
            const netCostINR = netCostUSD * conversionRate;
            const lifetimeSavingsINR = lifetimeSavingsUSD * conversionRate;

            // 5. Render Results with Indian Formatting
            resultsContent.innerHTML = `
                <div class="result-row">
                    <span>Recommended System Size</span>
                    <span class="result-value">${recommendedKw} kW</span>
                </div>
                <div class="result-row">
                    <span>Estimated Gross Cost</span>
                    <span class="result-value">₹${Math.round(grossCostINR).toLocaleString('en-IN')}</span>
                </div>
                <div class="result-row">
                    <span>Gov. Subsidy (PM-Surya Ghar)</span>
                    <span class="result-value highlight-value">-₹${Math.round(subsidyINR).toLocaleString('en-IN')}</span>
                </div>
                <div class="result-row">
                    <span>Net Installation Cost</span>
                    <span class="result-value" style="color: #2563eb; font-weight: 700;">₹${Math.round(netCostINR).toLocaleString('en-IN')}</span>
                </div>
                <hr style="border-top: 1px solid #D1D5DB; margin: 1rem 0;">
                <div class="result-row">
                    <span>Estimated Break-even Period</span>
                    <span class="result-value">${breakEven} Years</span>
                </div>
                <div class="result-row">
                    <span>25-Year Lifetime Savings</span>
                    <span class="result-value highlight-value">₹${Math.round(lifetimeSavingsINR).toLocaleString('en-IN')}</span>
                </div>
            `;
        });
    }
});