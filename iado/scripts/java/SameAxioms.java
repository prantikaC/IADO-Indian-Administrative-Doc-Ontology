// Usage: java -cp HermiT.jar SameAxioms.java A B  -> compares the OWL axioms and ontology header of two files
import org.semanticweb.owlapi.apibinding.OWLManager;
import org.semanticweb.owlapi.model.*;
import java.io.File;
import java.util.*;
public class SameAxioms {
  public static void main(String[] a) throws Exception {
    OWLOntologyManager m1 = OWLManager.createOWLOntologyManager(); m1.setSilentMissingImportsHandling(true);
    OWLOntologyManager m2 = OWLManager.createOWLOntologyManager(); m2.setSilentMissingImportsHandling(true);
    OWLOntology x = m1.loadOntologyFromOntologyDocument(new File(a[0]));
    OWLOntology y = m2.loadOntologyFromOntologyDocument(new File(a[1]));
    Set<OWLAxiom> ax = new HashSet<OWLAxiom>(x.getAxioms()), ay = new HashSet<OWLAxiom>(y.getAxioms());
    Set<OWLAxiom> onlyX = new HashSet<OWLAxiom>(ax); onlyX.removeAll(ay);
    Set<OWLAxiom> onlyY = new HashSet<OWLAxiom>(ay); onlyY.removeAll(ax);
    boolean sameHeader = x.getOntologyID().equals(y.getOntologyID()) && x.getAnnotations().equals(y.getAnnotations())
        && x.getImportsDeclarations().equals(y.getImportsDeclarations());
    System.out.println(new File(a[0]).getName() + ": axioms " + ax.size() + " vs " + ay.size() + "; only in ttl " + onlyX.size()
        + "; only in owl " + onlyY.size() + "; same ontology IRI, version, header annotations and imports: " + sameHeader);
    int n = 0; for (OWLAxiom z : onlyX) { if (n++ < 5) System.out.println("  - " + z); }
    n = 0; for (OWLAxiom z : onlyY) { if (n++ < 5) System.out.println("  + " + z); }
  }
}
