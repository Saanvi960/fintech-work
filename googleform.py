<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FinFit Registration Form</title>
    <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
    <style>
        /* Define FinFit Colors */
        :root {
            --primary-green: #4CAF50;
            --dark-green: #388E3C;
            --light-green: #e8f5e9;
            --black: #000000;
            --white: #FFFFFF;
            --gray-text: #333;
            --border-color: #ccc;
        }

        body {
            font-family: 'Montserrat', sans-serif;
            background-color: #f5f5f5;
            padding: 20px;
        }

        .form-container {
            max-width: 650px;
            margin: 40px auto;
            background: var(--white);
            padding: 30px 40px;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            border-top: 5px solid var(--primary-green);
        }

        h2 {
            text-align: center;
            color: var(--black);
            font-size: 2em;
            margin-bottom: 5px;
        }

        .form-container p.subtitle {
            text-align: center;
            color: var(--dark-green);
            margin-bottom: 30px;
            font-size: 1.1em;
        }

        .form-section {
            border: 1px solid #eee;
            padding: 20px;
            margin-bottom: 25px;
            border-radius: 5px;
            background-color: #f9f9f9;
        }

        .form-section h3 {
            color: var(--primary-green);
            border-bottom: 2px solid var(--light-green);
            padding-bottom: 10px;
            margin-bottom: 15px;
            font-size: 1.4em;
            font-weight: 600;
        }

        .form-group {
            margin-bottom: 15px;
        }

        label {
            display: block;
            margin-bottom: 5px;
            font-weight: 600;
            color: var(--gray-text);
            font-size: 0.95em;
        }

        input[type="text"],
        input[type="email"],
        input[type="tel"],
        input[type="file"],
        select {
            width: 100%;
            padding: 10px 12px;
            border: 1px solid var(--border-color);
            border-radius: 4px;
            box-sizing: border-box;
            font-size: 1em;
            transition: border-color 0.3s;
        }

        input:focus, select:focus {
            border-color: var(--primary-green);
            outline: none;
            box-shadow: 0 0 5px rgba(76, 175, 80, 0.5);
        }

        .required::after {
            content: " *";
            color: red;
        }

        /* Radio Button Styling */
        .radio-group label {
            display: inline-block;
            margin-right: 20px;
            font-weight: 400;
            cursor: pointer;
        }
        .radio-group input[type="radio"] {
            margin-right: 5px;
        }

        /* Submit Button */
        button[type="submit"] {
            background-color: var(--primary-green);
            color: var(--white);
            padding: 15px 30px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 1.2em;
            font-weight: 700;
            transition: background-color 0.3s ease, transform 0.1s;
            display: block;
            width: 100%;
            margin-top: 30px;
        }

        button[type="submit"]:hover {
            background-color: var(--dark-green);
            transform: translateY(-2px);
        }

        /* Two-column layout for participant data (optional) */
        .participant-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
        }
        @media (max-width: 550px) {
            .participant-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>

    <div class="form-container">
        <h2>FinFit: Get Financially Fit</h2>
        <p class="subtitle">Official Registration Form - 18 Sept, 2025 | AB-2 Audi 1</p>

        <form action="/submit-registration" method="POST" enctype="multipart/form-data">
            
            <div class="form-section">
                <h3><i class="fas fa-users"></i> Registration Type</h3>
                
                <div class="form-group radio-group">
                    <label class="required">Select Registration Type:</label><br>
                    <input type="radio" id="individual" name="reg_type" value="Individual" required>
                    <label for="individual">Individual</label>

                    <input type="radio" id="duo" name="reg_type" value="Duo">
                    <label for="duo">Duo (2 Participants)</label>

                    <input type="radio" id="trio" name="reg_type" value="Trio">
                    <label for="trio">Trio (3 Participants)</label>
                </div>
                
                <div class="form-group" id="teamNameField">
                    <label for="team_name">Team Name</label>
                    <input type="text" id="team_name" name="team_name">
                </div>
            </div>

            <div class="form-section">
                <h3><i class="fas fa-user-check"></i> Participant 1 Details (Lead Contact)</h3>
                
                <div class="participant-grid">
                    <div class="form-group">
                        <label for="p1_name" class="required">Full Name</label>
                        <input type="text" id="p1_name" name="p1_name" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="p1_reg_no" class="required">Registration Number</label>
                        <input type="text" id="p1_reg_no" name="p1_reg_no" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="p1_email" class="required">Email Address</label>
                        <input type="email" id="p1_email" name="p1_email" required>
                    </div>
                    
                    <div class="form-group">
                        <label for="p1_contact" class="required">Contact Number</label>
                        <input type="tel" id="p1_contact" name="p1_contact" required>
                    </div>
                </div>
                
                </div>

            <div class="form-section">
                <h3><i class="fas fa-money-check-alt"></i> Payment Confirmation</h3>
                <p style="font-size: 0.9em; margin-bottom: 20px; color: red;">
                    *Please complete payment before submitting and upload the proof below.*
                </p>
                
                <div class="form-group">
                    <label for="payment_screenshot" class="required">Upload Payment Screenshot (Demo)</label>
                    <input type="file" id="payment_screenshot" name="payment_screenshot" accept="image/*,application/pdf" required>
                </div>
                
                <div class="form-group">
                    <label for="transaction_id" class="required">Transaction ID / Reference Number</label>
                    <input type="text" id="transaction_id" name="transaction_id" required>
                </div>
            </div>

            <div class="form-section">
                <h3><i class="fas fa-share-alt"></i> Referral (Optional)</h3>
                
                <div class="form-group">
                    <label for="referral_name">Referral Name</label>
                    <input type="text" id="referral_name" name="referral_name">
                </div>
            </div>
            
            <button type="submit">Submit Registration</button>
            
            <p style="text-align: center; margin-top: 20px; font-size: 0.8em; color: #666;">
                By clicking submit, you agree to the event terms and conditions.
            </p>
        </form>
    </div>

</body>
</html>
