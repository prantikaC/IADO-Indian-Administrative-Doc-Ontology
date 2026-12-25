import org.semanticweb.owlapi.apibinding.OWLManager;
import org.semanticweb.owlapi.io.RDFXMLOntologyFormat;
import org.semanticweb.owlapi.model.*;
import org.semanticweb.owlapi.util.SimpleIRIMapper;
import java.io.File;
// Usage: java -cp HermiT.jar ToRdfXml.java IN.ttl OUT.owl [ontologyIRI=file.ttl ...]
// Writes IN.ttl as RDF/XML with the OWL API, keeping its prefixes and its owl:imports. The IRI=file pairs map
// imported IADO modules to local files, so nothing is fetched; other missing imports are skipped.
public class ToRdfXml {
  public static void main(String[] a) throws Exception {
    OWLOntologyManager m = OWLManager.createOWLOntologyManager();
    m.setSilentMissingImportsHandling(true);
    for (int i = 2; i < a.length; i++) {
      String[] p = a[i].split("=", 2);
      m.addIRIMapper(new SimpleIRIMapper(IRI.create(p[0]), IRI.create(new File(p[1]))));
    }
    OWLOntology o = m.loadOntologyFromOntologyDocument(new File(a[0]));
    RDFXMLOntologyFormat f = new RDFXMLOntologyFormat();
    OWLOntologyFormat in = m.getOntologyFormat(o);
    if (in.isPrefixOWLOntologyFormat()) f.copyPrefixesFrom(in.asPrefixOWLOntologyFormat());
    m.saveOntology(o, f, IRI.create(new File(a[1])));
  }
}
