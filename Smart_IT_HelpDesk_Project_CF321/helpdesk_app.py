import xml.etree.ElementTree as ET

def run_smart_helpdesk(owl_file):
    tree = ET.parse(owl_file)
    root = tree.getroot()
    ns = {
        'owl': 'http://www.w3.org/2002/07/owl#',
        'rdf': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#',
        'hd': 'http://www.semanticweb.org/iu/cf321/smart-helpdesk#'
    }

    service_to_team = {}
    issues = []

    for ind in root.findall('owl:NamedIndividual', ns):
        about = ind.attrib.get('{http://www.w3.org/1999/02/22-rdf-syntax-ns#}about', '')
        name = about.split('#')[-1]

        sup = ind.find('hd:supportedBy', ns)
        if sup is not None:
            team = sup.attrib.get('{http://www.w3.org/1999/02/22-rdf-syntax-ns#}resource', '').split('#')[-1]
            service_to_team[name] = team

        aff = ind.find('hd:affectsService', ns)
        if aff is not None:
            service = aff.attrib.get('{http://www.w3.org/1999/02/22-rdf-syntax-ns#}resource', '').split('#')[-1]
            ticket_el = ind.find('hd:ticketId', ns)
            ticket_id = ticket_el.text if ticket_el is not None else "N/A"
            issues.append((ticket_id, name, service))

    print("=== Smart IT Help Desk - Inferred Routing Results ===")
    for ticket_id, issue, service in issues:
        inferred_team = service_to_team.get(service, "Unassigned")
        print(f"[{ticket_id}] Issue: {issue} | Service: {service} -> Assigned Team: {inferred_team}")

if __name__ == "__main__":
    run_smart_helpdesk("smart_helpdesk.owl")