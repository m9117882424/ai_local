from app.adapters.arvento import dataset_xml_to_rows


def test_dataset_xml_to_rows():
    xml = """<?xml version='1.0'?>
    <DataSet xmlns='http://www.arvento.com/'>
      <Table><NodeNo>101</NodeNo><LicensePlate>33ABC123</LicensePlate></Table>
      <Table><NodeNo>102</NodeNo><LicensePlate>33XYZ456</LicensePlate></Table>
    </DataSet>"""
    rows = dataset_xml_to_rows(xml)
    assert rows == [
        {"NodeNo": "101", "LicensePlate": "33ABC123"},
        {"NodeNo": "102", "LicensePlate": "33XYZ456"},
    ]
