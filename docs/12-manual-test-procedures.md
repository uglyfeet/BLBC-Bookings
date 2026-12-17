# Manual Test Procedures

## 1. Introduction

This document records the manual testing carried out on the BLBC Booking System.

Testing is performed from the perspective of a customer using the website, as well as checking that booking information is correctly managed.

The tests cover four areas:

- Functionality
- Usability
- Responsiveness
- Data management

Each test records the procedure, expected result, actual result and outcome.

## 2. Functionality and Usability Testing

The following tests check that customers can navigate the website and complete the main booking tasks successfully.

### Test 1 – Customer registration and login

**Procedure:**
1. Open the registration page.
2. Complete the registration form with valid details.
3. Submit the form.
4. Complete email verification.
5. Log out and log back in using the registered account.

**Expected result:** The account is created after successful email verification. The customer can subsequently log in without repeating email verification.

**Actual result:** The account was created successfully and the customer could log in again.

**Outcome:** Passed

### Test 2 – Selecting a room for booking

**Procedure:**
1. Open the home page.
2. Select a room using its Book this room button.
3. Check the booking form.

**Expected result:** The booking form opens with the selected room already chosen.

**Actual result:** The correct room was automatically selected.

**Outcome:** Passed

### Test 3 – Checking room availability

**Procedure:**
1. Open the Availability page.
2. Check the date displayed by default.
3. Check the availability table.
4. Select another date and view its availability.

**Expected result:** Today's date is displayed by default. Existing bookings appear in the correct room and time slots. Selecting another date displays availability for that date.

**Actual result:** Today's date and existing bookings were displayed correctly. Selecting another date also worked.

**Outcome:** Passed

### Test 4 – Making a booking

**Procedure:**
1. Log in to a customer account.
2. Open the booking form.
3. Select a room, date, start time and end time.
4. Submit the booking.

**Expected result:** The booking is saved against the logged-in customer and the customer is redirected to a dedicated confirmation page displaying the booking reference, booking details and pending payment and approval information.

**Actual result:** The booking was successfully created. The dedicated confirmation page displayed the correct booking reference and details, together with the pending payment and approval information.

**Outcome:** Passed

### Test 5 – Viewing existing bookings

**Procedure:**
1. Log in to a customer account.
2. Open My Bookings.
3. Select View Booking for an existing booking.

**Expected result:** The customer can see the details of their booking.

**Actual result:** The booking details were displayed correctly.

**Outcome:** Passed

### Test 6 – Editing a booking

**Procedure:**
1. Open My Bookings.
2. Select View Booking.
3. Select Edit Booking.
4. Change the booking details.
5. Save the changes.
6. Return to My Bookings and check the updated details.

**Expected result:** The changes are saved and displayed correctly. The booking returns to Pending for church approval.

**Actual result:** The booking was successfully updated and the changes were displayed correctly.

**Outcome:** Passed

### Test 7 – Cancelling a booking edit

**Procedure:**
1. Open an existing booking.
2. Select Edit Booking.
3. Select Cancel without saving any changes.

**Expected result:** The customer returns to My Bookings and the original booking remains unchanged.

**Actual result:** The customer returned to My Bookings and the booking remained unchanged.

**Outcome:** Passed

### Test 8 – Confirming booking deletion

**Procedure:**
1. Open an existing booking.
2. Select Confirm Delete.
3. When the confirmation prompt appears, select Cancel.
4. Check that the booking remains.
5. Repeat the process and select OK.

**Expected result:** Selecting Cancel keeps the booking. Selecting OK deletes it.

**Actual result:** Both options worked correctly. The booking remained after cancellation and was deleted after confirmation.

**Outcome:** Passed

## 3. Data Management and Validation Testing

### Test 9 – Preventing bookings in the past

**Procedure:**
1. Log in to a customer account.
2. Open the booking form.
3. Select a date in the past.
4. Attempt to submit the booking.

**Expected result:** The system rejects the booking and displays an appropriate error message.

**Actual result:** The booking was rejected because the selected date was in the past.

**Outcome:** Passed

### Test 10 – Preventing double bookings

**Procedure:**
1. Create a booking for a particular room and time.
2. Attempt to create another booking for the same room and an overlapping time.
3. Submit the second booking.

**Expected result:** The system prevents the overlapping booking.

**Actual result:** The conflicting booking was prevented.

**Outcome:** Passed

### Test 11 – Checking booking information is saved

**Procedure:**
1. Create a booking through the website.
2. Open My Bookings.
3. Check the booking details.
4. Open the Django administration area and locate the booking.

**Expected result:** The booking is stored in the database and its details are available to the customer and administrator.

**Actual result:** The booking details were displayed correctly in My Bookings and Django admin.

**Outcome:** Passed

### Test 12 – Checking booking deletion

**Procedure:**
1. Delete an existing booking through the website.
2. Return to My Bookings.
3. Check that the deleted booking is no longer displayed.
4. Check that its previously booked time slot is available again.

**Expected result:** The booking is removed and its time slot becomes available.

**Actual result:** The booking was successfully deleted and the time slot became available.

**Outcome:** Passed

## 4. Responsive Testing

### Test 13 – Desktop display

**Procedure:**
1. Open the website on a desktop computer.
2. Visit the Home, Availability and Booking pages.
3. Check that the content, navigation and forms display correctly.

**Expected Result:**  
All pages should display correctly, with readable text, working navigation and usable forms.

**Actual Result:**  
The pages displayed correctly on the desktop, and navigation and forms worked as expected.

**Outcome:** Passed.

### Test 14 – Mobile display

**Procedure:**
1. Open the website on a mobile device.
2. Visit the Home, Availability and Booking pages.
3. Check the navigation, page layout and forms.

**Expected Result:**  
The pages should adapt to the smaller screen. Content should remain readable and navigation and forms should be usable.

**Actual Result:**  
The pages displayed correctly on mobile, with the layout adapting to the smaller screen.

**Outcome:** Passed.

### Test 15 – Tablet display

**Procedure:**
1. Open the website on a tablet.
2. View the pages in portrait and landscape orientation.
3. Check the Home, Availability and Booking pages.

**Expected Result:**  
The layout should adapt to both orientations, with content, navigation and forms remaining usable.

**Actual Result:**  
The pages displayed correctly in both portrait and landscape orientations.

**Outcome:** Passed.

### Test 16 – Booking confirmation page

**Procedure:**
1. Submit a valid room booking.
2. Check that the confirmation page displays the booking reference and details.
3. Check that the pending payment and approval information is displayed.
4. Refresh the confirmation page.
5. Check that the same confirmation details remain displayed.
6. Check My Bookings to ensure no duplicate booking has been created.

**Expected result:** The confirmation page displays the correct booking information and explains that payment and approval are required. Refreshing the page does not create another booking.

**Actual result:** The confirmation page displayed the correct information. Refreshing the page retained the same booking reference and did not create a duplicate booking.

**Outcome:** Passed

## User Feedback

Friends and family members were asked to review the improved booking system and provide feedback on its usability.

The feedback was positive. Users felt that the website looked better and was easier to navigate and use.

This feedback helped confirm that the improvements to the customer journey and booking process had made the application more user-friendly.

## 5. Overall Test Results

The manual tests recorded in this document were completed successfully.

Testing covered:

- Customer registration and login.
- Booking creation, viewing, editing and deletion.
- Room availability and booking validation.
- Correct storage and display of booking information.
- Website usability and navigation.
- Responsive display on desktop, mobile and tablet devices.
- Booking confirmation and prevention of duplicate bookings.

The results show that the main booking functions work as expected and that the website can be used across different screen sizes.

Any improvements identified during testing are recorded in the testing strategy document.