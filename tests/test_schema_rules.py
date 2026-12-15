"""Checks that the adapt copy can sit beside LOKF and the neighbours' copies."""

import hashlib
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).parent.parent

# What a host may import beside this schema's adapt copy: LOKF's schema, pinned
# by the sidecar, and the adapt copies other lmodel repositories release. Each
# neighbour is the schema asset of a release, downloaded and checked against
# the release's .sha256 and its build-provenance attestation, and pinned here
# by that checksum.
COPY = ROOT / ".lokf" / "schema" / "nist-ai-600-1.yaml"
LOKF = ROOT / ".lokf" / "schema" / "lokf.yaml"
# lmodel/nist-ai-100-1's copy, from its feat/first-release branch at commit ba06558,
# until its first release. Then the file becomes the release's asset, with its checksum.
AI_RMF_COPY = "nist-ai-100-1.yaml"
AI_RMF_SHA256 = "a9498259b8ff781fa3c24e668f5258146fe1fc4cd6e08c2aac394cb63b76a3c9"
NEIGHBOURS = {
    # lmodel/slsa v0.10.0, schema-v0.10.0-slsa.yaml
    "slsa.yaml": "9eeb68decc918565886794fe4eb6e32e1fee0620688cc699961c227242a2f4c2",
    # lmodel/github-actions v0.5.0, schema-v0.5.0-github-actions.yaml
    "github-actions.yaml": "375794f7343936ae8c555e8c060c2790346661e7d81fa84d15a761fd5a329969",
    # lmodel/in-toto v0.3.0, schema-v0.3.0-in-toto.yaml
    "in-toto.yaml": "b1d15be557adfbcd538ab75ec9d43f558027d4bcbd150d72d370e83c9602f25b",
    # lmodel/oscal v0.1.2, schema-v0.1.2-oscal.yaml
    "oscal.yaml": "4eb56d7d1106463ed0a2255a29af14b8d619741acc29863d1e86eb3f8923c710",
    # lmodel/spdx v0.1.1, schema-v0.1.1-spdx.yaml
    "spdx.yaml": "3411cf5d19b1955f0362988c542984e4c817417c7b7b7892647aba1adf1ddd4a",
    # lmodel/nist-sp-800-218 v0.1.1, schema-v0.1.1-nist-sp-800-218.yaml
    "nist-sp-800-218.yaml": "479824cdd95e52226a35ff3a471b7ce93239635ccd5db7ac72a8143cdd1d8495",
    # lmodel/nist-sp-800-53 v0.1.0, schema-v0.1.0-nist-sp-800-53.yaml
    "nist-sp-800-53.yaml": "d32a989b5b855281cb45d707bf59cf52b125f05a09c54930e2b4d45c174c0d99",
    # lmodel/nist-sp-800-171 v0.1.0, schema-v0.1.0-nist-sp-800-171.yaml
    "nist-sp-800-171.yaml": "d204efa6653692da665f8604a8fb8bf445f04b37f41460a5ce2853a014b2982f",
    # lmodel/nist-csf-v2 v0.2.0, schema-v0.2.0-nist-csf-v2.yaml
    "nist-csf-v2.yaml": "f5819af21a3dbd4bd758987f166831df35aab9942a650156f6873d10d01a0dcc",
    # lmodel/iso27001 v0.1.0, schema-v0.1.0-iso27001.yaml
    "iso27001.yaml": "f5ca519043cd994c41f286f84ebc2ea510121bd2129d83c017f73a3d24ee2fe1",
    # lmodel/stix v0.1.0, schema-v0.1.0-stix.yaml
    "stix.yaml": "3837d097c0cd48e0d2a98d118003c099d1290333f5b973aee85a7017bae344c9",
    # lmodel/attack v0.1.1, schema-v0.1.1-attack.yaml
    "attack.yaml": "c2e436b0d8ab0e60a8d6557b3ba32894e0b0d23b866f1e0c0d608a97e9f5f08e",
    # lmodel/uco v0.3.0, schema-v0.3.0-uco.yaml
    "uco.yaml": "78bc3a266fa463ba380da7290adcbdfb1b8e1b7cef1ceb992bf8b1bed9b7b758",
    # lmodel/cve v0.1.0, schema-v0.1.0-cve.yaml
    "cve.yaml": "33e6086a81ac8e4cdc1e6143598cfcc961cbc1864ad9268773da9e863c652a73",
    # lmodel/kev-catalog v0.1.0, schema-v0.1.0-kev-catalog.yaml
    "kev-catalog.yaml": "76bdff7d02cc34ac6a14314692e316b005649a34f442eaf54c2846b1dac5396c",
    # lmodel/nist-nvd v0.1.0, schema-v0.1.0-nist-nvd.yaml
    "nist-nvd.yaml": "69dc8a9b34cc6646cf44515c121c8924c4e07232a9699e31065fb8930ed8be40",
    # lmodel/cwe v0.1.0, schema-v0.1.0-cwe.yaml
    "cwe.yaml": "1b2bb4c1beb089f031adc8861572b98ddf0b42f0ed3c6e5c3bfbc0f767b032cd",
    # lmodel/capec v0.1.0, schema-v0.1.0-capec.yaml
    "capec.yaml": "613164c0520384919de7d353ff87debb4e82938cec861158d151b41edd506d46",
    # lmodel/gist v0.7.1, schema-v0.7.1-gist.yaml
    "gist.yaml": "f7283f1c1df4aa6b6e2803e0645c2b1cb2eab37815642a6616d8034feb26d94d",
}
NEIGHBOUR_DIR = ROOT / "tests" / "neighbours"
ELEMENT_KINDS = ("classes", "enums", "types", "subsets")

# Keys the copy shares with a neighbour. LinkML keeps one namespace, and the
# JSON-LD context gives each key one IRI across a composite, whether it is a
# slot or an attribute on either side, so a shared key projects under one
# vocabulary's IRI. The copy shares none, so a new overlap fails the test.
SHARED_WITH_NEIGHBOURS = {name: set() for name in NEIGHBOURS}

# The classes `just lokf-adapt` re-roots on Concept, which the README lists
# for the plugins' Known LOKF types setting.
ROOTS = {
    "AiRmfRecord",
    "GaiRisk",
    "GaiSubcategory",
    "GaiPrimaryConsideration",
    "GaiStructuredFeedback",
}

MAPPING_KEYS = (
    "mappings",
    "exact_mappings",
    "close_mappings",
    "related_mappings",
    "narrow_mappings",
    "broad_mappings",
)


def _names(path):
    """Each kind of element a schema file declares, and every slot and
    attribute name with the IRI it expands to."""
    doc = yaml.safe_load(path.read_text())
    prefixes = doc.get("prefixes") or {}

    def expand(curie):
        prefix, _, local = curie.partition(":")
        return prefixes[prefix] + local if prefix in prefixes else curie

    default = doc.get("default_prefix")
    elements = {kind: set(doc.get(kind) or {}) for kind in ELEMENT_KINDS}
    slots = {}
    owners = [doc.get("slots") or {}]
    owners += [
        (cls or {}).get("attributes") or {}
        for cls in (doc.get("classes") or {}).values()
    ]
    for owner in owners:
        for name, slot in owner.items():
            uri = (slot or {}).get("slot_uri") or f"{default}:{name}"
            slots.setdefault(name, set()).add(expand(uri))
    return elements, slots


def _mappings(node):
    """Every mapping value anywhere in a parsed schema file."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key in MAPPING_KEYS:
                yield from value if isinstance(value, list) else [value]
            else:
                yield from _mappings(value)
    elif isinstance(node, list):
        for item in node:
            yield from _mappings(item)


def test_neighbours_are_the_released_assets():
    """Each neighbour copy is byte for byte the asset its release published."""
    assert {p.name for p in NEIGHBOUR_DIR.iterdir()} == {*NEIGHBOURS, AI_RMF_COPY}
    digest = hashlib.sha256((NEIGHBOUR_DIR / AI_RMF_COPY).read_bytes()).hexdigest()
    assert digest == AI_RMF_SHA256
    for name, sha256 in NEIGHBOURS.items():
        digest = hashlib.sha256((NEIGHBOUR_DIR / name).read_bytes()).hexdigest()
        assert digest == sha256, name


def test_names_apart_from_lokf():
    """No class, enum, type or subset name of the copy is LOKF's, and a slot
    name the two share carries LOKF's IRI."""
    elements, slots = _names(COPY)
    their_elements, their_slots = _names(LOKF)
    for kind in ELEMENT_KINDS:
        assert not elements[kind] & their_elements[kind], kind
    for name in slots.keys() & their_slots.keys():
        assert slots[name] == their_slots[name], name


def test_names_apart_from_the_released_neighbours():
    """A class, enum, type or subset name is the copy's alone, and the only
    keys it shares with a neighbour are the listed ones."""
    elements, slots = _names(COPY)
    for name in NEIGHBOURS:
        their_elements, their_slots = _names(NEIGHBOUR_DIR / name)
        for kind in ELEMENT_KINDS:
            assert not elements[kind] & their_elements[kind], (name, kind)
        assert slots.keys() & their_slots.keys() == SHARED_WITH_NEIGHBOURS[name], name


def test_copy_roots_the_concept_classes():
    """The copy re-roots exactly the listed classes on Concept and imports nothing
    but the LinkML types and LOKF."""
    doc = yaml.safe_load(COPY.read_text())
    rooted = {
        name for name, cls in doc["classes"].items() if cls.get("is_a") == "Concept"
    }
    assert rooted == ROOTS
    assert doc["imports"] == ["linkml:types", "lokf"]


def test_mappings_use_a_bound_prefix():
    """Every mapping in the copy is a CURIE whose prefix the copy binds. A full
    address that no prefix covers makes every `lokf convert --schema` over the
    copy warn that it has no namespace."""
    doc = yaml.safe_load(COPY.read_text())
    prefixes = doc.get("prefixes") or {}
    mappings = list(_mappings(doc))
    assert mappings
    for mapping in mappings:
        prefix, sep, _ = mapping.partition(":")
        assert sep and prefix in prefixes, mapping


@pytest.mark.parametrize("prefix", ["oscal", "stix", "spdx_software", "nist_ai_100_1"])
def test_mappings_name_a_class_of_the_neighbour(prefix):
    """Every mapping to a neighbour names a class of its copy: its class_uri, or
    `<prefix>:<Name>` for a class that declares none."""
    doc = yaml.safe_load(COPY.read_text())
    file = {
        "spdx_software": "spdx",
        "nist_ai_100_1": "nist-ai-100-1",
    }.get(prefix, prefix)
    neighbour = yaml.safe_load((NEIGHBOUR_DIR / f"{file}.yaml").read_text())
    iris = {
        (cls or {}).get("class_uri") or f"{neighbour['default_prefix']}:{name}"
        for name, cls in neighbour["classes"].items()
    }
    mappings = [m for m in _mappings(doc) if m.startswith(f"{prefix}:")]
    assert mappings
    for mapping in mappings:
        assert mapping in iris, mapping


def test_every_mapping_prefix_is_checked():
    """A mapping names a neighbour the test above reads."""
    doc = yaml.safe_load(COPY.read_text())
    prefixes = {m.partition(":")[0] for m in _mappings(doc)}
    assert prefixes <= {"oscal", "stix", "spdx_software", "nist_ai_100_1"}


def test_a_class_attribute_keeps_its_publications_iri():
    """Each class attribute takes the prefix of its class, so an attribute of a class
    vendored from lmodel/nist-ai-100-1 keeps that schema's IRI."""
    doc = yaml.safe_load(COPY.read_text())
    default = doc["default_prefix"]
    for name, cls in doc["classes"].items():
        prefix = (cls.get("class_uri") or f"{default}:{name}").partition(":")[0]
        for attr, body in (cls.get("attributes") or {}).items():
            written = (body or {}).get("slot_uri") or f"{default}:{attr}"
            assert written == f"{prefix}:{attr}", (name, attr)


def test_the_ai_rmf_copy_differs_only_where_the_vendored_modules_do():
    """What this copy shares with lmodel/nist-ai-100-1's copy is what it vendors, spelled
    alike, so lmodel/nist-ai-rmf's copy can hold each of them once."""
    mine = yaml.safe_load(COPY.read_text())
    theirs = yaml.safe_load((NEIGHBOUR_DIR / AI_RMF_COPY).read_text())

    def same(entry, name):
        """The element without the IRI this copy writes out, which must be the other's."""
        entry = dict(entry)
        written = entry.pop("enum_uri", None)
        assert written in (None, f"nist_ai_100_1:{name}"), name
        return entry

    for kind in ("types", "enums"):
        for name in set(mine.get(kind) or {}) & set(theirs.get(kind) or {}):
            assert same(mine[kind][name], name) == same(theirs[kind][name], name), name
    assert set(mine["classes"]) & set(theirs["classes"]) == {
        "AiRmfRecord",
        "AiRmfProfile",
    }

    def same_class(entry):
        """The class with each attribute's written IRI checked and taken out."""
        entry = dict(entry)
        if "attributes" in entry:
            attributes = {}
            for attr, body in (entry["attributes"] or {}).items():
                body = dict(body or {})
                written = body.pop("slot_uri", None)
                assert written in (None, f"nist_ai_100_1:{attr}"), attr
                attributes[attr] = body
            entry["attributes"] = attributes
        return entry

    assert same_class(mine["classes"]["AiRmfProfile"]) == same_class(
        theirs["classes"]["AiRmfProfile"]
    )
