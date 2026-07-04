from django.shortcuts import render
from .forms import ViolationForm
from .yolo_utils import detect_objects


def upload_image(request):

    processed_image_url = None

    if request.method == 'POST':

        form = ViolationForm(request.POST, request.FILES)

        if form.is_valid():

            violation = form.save()

            image_path = violation.image.path

            processed_path, helmet_detected = detect_objects(image_path)

            relative_path = processed_path.split("media\\")[-1]

            violation.processed_image = relative_path
            violation.helmet_detected = helmet_detected

            violation.save()

            processed_image_url = violation.processed_image.url

    else:
        form = ViolationForm()

    return render(
        request,
        "safety/upload.html",
        {
            "form": form,
            "processed_image_url": processed_image_url
        }
    )