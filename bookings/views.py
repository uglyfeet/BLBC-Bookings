
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import RegistrationForm
from datetime import date, datetime, timedelta
from decimal import Decimal
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from .models import Booking, Customer, Room
from django.utils.dateparse import parse_date
import random


def register(request):
    """Register a new customer and send an email verification code."""

    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data["email"]
            user.is_active = False
            user.save()

            verification_code = str(random.randint(100000, 999999))

            request.session["registration_code"] = verification_code
            request.session["registration_expiry"] = (
                datetime.now().timestamp() + 600
            )
            request.session["registration_user_id"] = user.id
            request.session["registration_name"] = form.cleaned_data["name"]
            request.session["registration_phone"] = form.cleaned_data["phone"]

            send_mail(
                "BLBC Account Verification",
                f"Your verification code is: {verification_code}",
                "welch.antony@gmail.com",
                [user.email],
            )

            messages.success(
                request,
                "A verification code has been sent to your email address.",
            )
            return redirect("register_verification")

    else:
        form = RegistrationForm()

    return render(
        request,
        "bookings/register.html",
        {"form": form},
    )


def register_verification(request):
    """Verify a new customer's email address."""

    if request.method == "POST":
        code = request.POST.get("code", "").strip()
        saved_code = request.session.get("registration_code")
        expiry = request.session.get("registration_expiry")

        if not expiry or datetime.now().timestamp() > expiry:
            messages.error(
                request,
                "Your verification code has expired. Please register again.",
            )
            return redirect("register")

        if code == saved_code and saved_code:
            user_id = request.session.get("registration_user_id")
            user = get_object_or_404(User, id=user_id, is_active=False)

            user.is_active = True
            user.save()

            Customer.objects.create(
                user=user,
                name=request.session["registration_name"],
                phone=request.session["registration_phone"],
                email=user.email,
            )

            login(request, user)

            for key in [
                "registration_code",
                "registration_expiry",
                "registration_user_id",
                "registration_name",
                "registration_phone",
            ]:
                request.session.pop(key, None)

            messages.success(
                request,
                "Your account has been verified. Welcome!",
            )
            return redirect("home")

        messages.error(request, "Invalid verification code.")

    return render(
        request,
        "bookings/register_verification.html",
    )


def home(request):
    """Display the home page with available rooms."""

    rooms = Room.objects.filter(available=True)

    return render(request, "bookings/home.html", {"rooms": rooms})


@login_required
def booking(request):
    """Allow a logged-in customer to make a room booking."""

    customer = request.user.customer

    if request.method == "POST":
        room = get_object_or_404(
            Room,
            id=request.POST.get("room"),
            available=True,
        )

        date_value = request.POST.get("date")
        start_time = request.POST.get("start_time")
        end_time = request.POST.get("end_time")

        booking_date = datetime.strptime(
            date_value, "%Y-%m-%d"
        ).date()

        if booking_date < date.today():
            messages.error(
                request,
                "You cannot book a date in the past.",
            )

        elif (
            booking_date == date.today()
            and start_time <= datetime.now().strftime("%H:%M")
        ):
            messages.error(
                request,
                "You cannot book a time that has already passed.",
            )

        elif end_time <= start_time:
            messages.error(
                request,
                "The end time must be after the start time.",
            )

        else:
            overlapping_booking = Booking.objects.filter(
                room=room,
                date=booking_date,
                start_time__lt=end_time,
                end_time__gt=start_time,
            ).exists()

            if overlapping_booking:
                messages.error(
                    request,
                    "This room is already booked for the selected time.",
                )

            else:
                start = datetime.strptime(start_time, "%H:%M")
                end = datetime.strptime(end_time, "%H:%M")

                duration = Decimal(
                    (end - start).total_seconds()
                ) / Decimal(3600)

                fee = duration * room.hourly_rate

                booking_reference = str(
                    random.randint(100000, 999999)
                )

                Booking.objects.create(
                    customer=customer,
                    room=room,
                    date=booking_date,
                    start_time=start_time,
                    end_time=end_time,
                    booking_reference=booking_reference,
                    fee=fee,
                )

                send_mail(
                    "BLBC Booking Confirmation",
                    (
                        f"Your booking has been received.\n\n"
                        f"Booking reference: {booking_reference}\n"
                        f"Room: {room.name}\n"
                        f"Date: {booking_date}\n"
                        f"Start time: {start_time}\n"
                        f"End time: {end_time}\n"
                        f"Fee: £{fee:.2f}\n\n"
                        "Your booking is currently pending approval."
                    ),
                    "welch.antony@gmail.com",
                    [customer.email],
                )

                return redirect(
                    "booking_confirmation",
                    booking_reference=booking_reference,
                )

    rooms = Room.objects.filter(available=True)

    return render(
        request,
        "bookings/booking.html",
        {
            "rooms": rooms,
            "selected_room_id": request.GET.get("room"),
            "selected_date": request.GET.get("date", ""),
        },
    )


def availability(request):
    """Display the availability of rooms for a selected date."""
    rooms = Room.objects.filter(available=True)

    selected_date = request.GET.get("date") or date.today().isoformat()
    selected_date_display = ""

    if selected_date:
        parsed_date = parse_date(selected_date)
        if parsed_date:
            selected_date_display = parsed_date.strftime("%d/%m/%Y")

    times = [
        "08:00",
        "08:30",
        "09:00",
        "09:30",
        "10:00",
        "10:30",
        "11:00",
        "11:30",
        "12:00",
        "12:30",
        "13:00",
        "13:30",
        "14:00",
        "14:30",
        "15:00",
        "15:30",
        "16:00",
        "16:30",
        "17:00",
        "17:30",
        "18:00",
        "18:30",
        "19:00",
        "19:30",
        "20:00",
        "20:30",
        "21:00",
        "21:30",
        "22:00",
    ]

    bookings = Booking.objects.filter(
        date=selected_date
    ).order_by("start_time")

    booked_slots = []

    for booking in bookings:
        current_time = booking.start_time

        while current_time < booking.end_time:
            booked_slots.append(
                {
                    "room": booking.room.id,
                    "time": current_time.strftime("%H:%M"),
                }
            )

            current_time = (
                datetime.combine(
                    booking.date,
                    current_time,
                )
                + timedelta(minutes=30)
            ).time()

    return render(
        request,
        "bookings/availability.html",
        {
            "rooms": rooms,
            "bookings": bookings,
            "times": times,
            "booked_slots": booked_slots,
            "selected_date": selected_date,
            "selected_date_display": selected_date_display,
        },
    )


def terms(request):
    """Display the terms and conditions page."""
    return render(request, "bookings/terms.html")


@login_required
def manage_bookings(request):
    """Display the logged-in customer's bookings."""

    bookings = Booking.objects.filter(
        customer__user=request.user
    ).order_by("-date", "-start_time")

    return render(
        request,
        "bookings/manage_bookings.html",
        {"bookings": bookings},
    )


@login_required
def edit_booking(request, booking_id):
    """Allow a verified customer to edit their booking."""

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        customer__user=request.user,
    )
    rooms = Room.objects.filter(available=True)

    times = []
    current_time = datetime.strptime("08:00", "%H:%M")
    closing_time = datetime.strptime("22:00", "%H:%M")

    while current_time <= closing_time:
        times.append(current_time.strftime("%H:%M"))
        current_time += timedelta(minutes=30)

    if request.method == "POST":
        date_value = request.POST.get("date", "")
        room_id = request.POST.get("room", "")
        start_time = request.POST.get("start_time", "")
        end_time = request.POST.get("end_time", "")

        try:
            booking_date = datetime.strptime(
                date_value, "%Y-%m-%d"
            ).date()
            start = datetime.strptime(start_time, "%H:%M")
            end = datetime.strptime(end_time, "%H:%M")
            room = get_object_or_404(
                rooms, id=room_id
            )
        except (ValueError, TypeError):
            messages.error(
                request,
                "Please enter valid booking details.",
            )
            return render(
                request,
                "bookings/edit_booking.html",
                {
                    "booking": booking,
                    "rooms": rooms,
                    "times": times,
                },
            )

        if booking_date < date.today():
            messages.error(
                request, "You cannot choose a past date."
            )

        elif (
            booking_date == date.today()
            and start_time <= datetime.now().strftime("%H:%M")
        ):
            messages.error(
                request,
                "You cannot choose a time that has already passed.",
            )

        elif end_time <= start_time:
            messages.error(
                request,
                "The end time must be after the start time.",
            )

        elif Booking.objects.filter(
            room=room,
            date=booking_date,
            start_time__lt=end_time,
            end_time__gt=start_time,
        ).exclude(id=booking.id).exists():
            messages.error(
                request,
                "That room is already booked for this time.",
            )

        else:
            duration = Decimal(
                str((end - start).total_seconds() / 3600)
            )
            booking.room = room
            booking.date = booking_date
            booking.start_time = start_time
            booking.end_time = end_time
            booking.fee = duration * room.hourly_rate
            booking.status = "Pending"
            booking.save()

            send_mail(
                "BLBC Booking Confirmation - Amended",
                (
                    "Your booking has been amended successfully.\n\n"
                    f"Booking reference: {booking.booking_reference}\n"
                    f"Room: {booking.room.name}\n"
                    f"Date: {booking.date}\n"
                    f"Start time: {booking.start_time}\n"
                    f"End time: {booking.end_time}\n"
                    f"Fee: £{booking.fee:.2f}\n\n"
                    "Your amended booking is now pending approval."
                ),
                "welch.antony@gmail.com",
                [booking.customer.email],
            )

            messages.success(
                request,
                "Your booking has been updated and is pending approval.",
            )
            return redirect("manage_bookings")

    return render(
        request,
        "bookings/edit_booking.html",
        {
            "booking": booking,
            "rooms": rooms,
            "times": times,
        },
    )


@login_required
def manage_booking_detail(request, booking_id):
    """Show a customer's own booking details."""

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        customer__user=request.user,
    )

    return render(
        request,
        "bookings/manage_booking_detail.html",
        {"booking": booking},
    )


@login_required
def delete_booking(request, booking_id):
    """Allow a verified customer to delete their booking."""

    if request.method != "POST":
        return redirect(
            "manage_booking_detail",
            booking_id=booking_id,
        )

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        customer__user=request.user,
    )
    booking.delete()

    messages.success(request, "Your booking has been deleted.")

    return redirect("manage_bookings")


@login_required
def booking_confirmation(request, booking_reference):
    """Display confirmation details for a submitted booking."""

    booking = get_object_or_404(
        Booking,
        booking_reference=booking_reference,
        customer=request.user.customer,
    )

    return render(
        request,
        "bookings/booking_confirmation.html",
        {"booking": booking},
    )
