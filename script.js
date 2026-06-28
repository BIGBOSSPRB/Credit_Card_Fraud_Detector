        // Form submission handler
        document.getElementById('fraudForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            // Show loading status
            showStatus('Analyzing transaction...', '');
            
            // Collect form data
            const formData = {
                distance_from_home: parseFloat(document.getElementById('distance_from_home').value),
                distance_from_last_transaction: parseFloat(document.getElementById('distance_from_last_transaction').value),
                ratio_to_median_purchase_price: parseFloat(document.getElementById('ratio_to_median_purchase_price').value),
                repeat_retailer: parseInt(document.getElementById('repeat_retailer').value),
                used_chip: parseInt(document.getElementById('used_chip').value),
                used_pin_number: parseInt(document.getElementById('used_pin_number').value),
                online_order: parseInt(document.getElementById('online_order').value)
            };
            
            console.log("Sending data to server:", formData);
            
            try {
                const response = await fetch('http://127.0.0.1:5001/analyze-risk', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(formData)
                });
                
                if (!response.ok) {
                    throw new Error(`Server error: ${response.status}`);
                }
                
                const result = await response.json();
                console.log("Server response:", result);
                
                // Update UI with results
                updateResultDisplay(result);
                showStatus('Analysis complete!', 'success');
                
            } catch (error) {
                console.error('Error:', error);
                showStatus(`Error: ${error.message}. Make sure Flask server is running on port 5000 nigga.`, 'error');
            }
        });
        
        // Function to update result display
        function updateResultDisplay(result) {
            const probability = (result.fraud_probability * 100);
            const isHighRisk = probability > 50;
            
            // Update probability text
            document.getElementById('probability').textContent = probability.toFixed(2);
            
            // Update probability bar
            const probabilityFill = document.getElementById('probabilityFill');
            probabilityFill.style.width = `${probability}%`;
            probabilityFill.style.background = isHighRisk 
                ? 'linear-gradient(90deg, #ff9800, #f44336)' 
                : 'linear-gradient(90deg, #4CAF50, #8BC34A)';
            
            // Update risk badge
            const riskBadge = document.getElementById('riskBadge');
            riskBadge.textContent = isHighRisk ? 'HIGH RISK!!!' : 'LOW RISK';
            riskBadge.className = isHighRisk ? 'risk-badge high-risk' : 'risk-badge low-risk';
            
            // Update recommendation
            const recommendation = document.getElementById('recommendation');
            if (isHighRisk) {
                recommendation.innerHTML = `
                    <strong>🚨 HIGH RISK DETECTED!</strong><br>
                    This transaction has a ${probability.toFixed(2)}% probability of being fraudulent.<br>
                    <strong>Recommended action:</strong> Block transaction and notify security team.
                `;
            } else {
                recommendation.innerHTML = `
                    <strong>LOW RISK TRANSACTION</strong><br>
                    This transaction appears legitimate with ${probability.toFixed(2)}% fraud probability.<br>
                    <strong>Recommended action:</strong> Approve transaction.
                `;
            }
            
            // Show result container with animation
            const resultContainer = document.getElementById('result');
            resultContainer.style.display = 'block';
            resultContainer.style.animation = 'fadeIn 0.5s';
        }
        
       
        function showStatus(message, type) {
            const statusDiv = document.getElementById('status');
            statusDiv.textContent = message;
            statusDiv.className = `status ${type}`;
            statusDiv.style.display = 'block';
            
           
            if (type === 'success') {
                setTimeout(() => {
                    statusDiv.style.display = 'none';
                }, 3000);
            }
        }
        
        
    
        function resetForm() {
            document.getElementById('fraudForm').reset();
            document.getElementById('result').style.display = 'none';
            document.getElementById('status').style.display = 'none';
        }
        
       
        window.onload = async function() {
            try {
                const response = await fetch('http://127.0.0.1:5001/health');
                if (response.ok) {
                    console.log('Server is running');
                }
            } catch (error) {
                console.log('Start Flask server on port 5001 to enable analysis.');
            }
            
            
            fillTestData();
        };
    