from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Student
from .xml_utils import parse_xml, xml_response


@csrf_exempt
def student_list_create(request):
    if request.method == "POST":
        data = parse_xml(request)

        student = Student.objects.create(
            name=data["name"],
            email=data["email"],
            age=int(data["age"])
        )

        return xml_response({
            "message": "Student created",
            "id": student.id
        })

    if request.method == "GET":
        students = Student.objects.all()

        xml = "<students>"
        for s in students:
            xml += f"""
            <student>
                <id>{s.id}</id>
                <name>{s.name}</name>
                <email>{s.email}</email>
                <age>{s.age}</age>
            </student>
            """
        xml += "</students>"

        return HttpResponse(xml, content_type="application/xml")


@csrf_exempt
def student_detail(request, student_id):
    try:
        student = Student.objects.get(id=student_id)
    except Student.DoesNotExist:
        return xml_response({"error": "Student not found"}, status=404)

    if request.method == "GET":
        return xml_response({
            "id": student.id,
            "name": student.name,
            "email": student.email,
            "age": student.age
        })

    if request.method == "PUT":
        data = parse_xml(request)
        student.name = data["name"]
        student.email = data["email"]
        student.age = int(data["age"])
        student.save()
        return xml_response({"message": "Student updated"})

    if request.method == "DELETE":
        student.delete()
        return xml_response({"message": "Student deleted"})
