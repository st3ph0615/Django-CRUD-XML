import xml.etree.ElementTree as ET
from django.http import HttpResponse


def parse_xml(request):
    tree = ET.fromstring(request.body)
    return {child.tag: child.text for child in tree}


def xml_response(data, status=200):
    root = ET.Element("response")
    for key, value in data.items():
        ET.SubElement(root, key).text = str(value)

    return HttpResponse(
        ET.tostring(root),
        content_type="application/xml",
        status=status
    )

