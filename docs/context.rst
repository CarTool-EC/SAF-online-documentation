Context
=======

Overview of the European Interoperability Framework (EIF)
---------------------------------------------------------

The `European Interoperability Framework (EIF)
<https://interoperable-europe.ec.europa.eu/collection/iopeu-monitoring/european-interoperability-framework-detail>`__,
adopted by the European Commission in 2017 as an annex to Communication
`COM(2017) 134 final
<https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52017DC0134>`__,
provides a structured approach to enable interoperable digital public
services across the European Union. It is designed to support public
administrations, businesses, and citizens by ensuring that digital services
can interact seamlessly across organisational and national boundaries. In
doing so, the framework aims to improve service quality, reduce duplication,
and strengthen cross-border collaboration. Its role extends beyond technical
guidance, positioning interoperability as a key enabler of an integrated and
efficient digital public sector.

Since 2024, the `Interoperable Europe Act
<https://eur-lex.europa.eu/eli/reg/2024/903/oj>`__ (Regulation (EU)
2024/903) has given this work a legal basis. It sets up a cooperation
framework for cross-border interoperability of public services in the
European Union and requires interoperability assessments for new or changed
trans-European digital public services.

To support the implementation of the EIF and its recommendations, the
European Commission has developed a set of solutions over time, such as:

- the `Interoperability Maturity Model (IMM)
  <https://interoperable-europe.ec.europa.eu/collection/nifo-national-interoperability-framework-observatory/glossary/term/interoperability-maturity-model>`__,
  which enables organisations to self-assess their interoperability
  performance and prioritise improvements;
- the solutions catalogue of the Interoperable Europe Portal (formerly
  Joinup), which facilitates the discovery and reuse of established digital
  solutions;
- the `National Interoperability Framework Observatory (NIFO)
  <https://interoperable-europe.ec.europa.eu/collection/nifo-national-interoperability-framework-observatory>`__,
  which provides country-level benchmarking and best practice exchange;
- the Sharing and Reuse Framework, which promotes collaborative development
  of IT solutions across public bodies.

This set of solutions continues to evolve. The Solution Architecture
Framework is one of them.

A central feature of the EIF is its systematic identification of
interoperability layers and barriers. These are categorised into four
levels: legal, organisational, semantic, and technical (LOST). Legal
barriers result from misaligned or unclear regulatory frameworks, and
organisational barriers stem from complex processes and fragmented
governance structures. Semantic barriers reflect inconsistencies in data
definitions and formats, while technical barriers arise from incompatible
systems and infrastructures. In the EIF conceptual model, these four layers
are framed by integrated public service governance and by an overarching
interoperability governance.

To address these barriers, the EIF prescribes targeted measures at each
layer. At the legal level, it calls for coherent legislation that supports
digital processes across jurisdictions. Organisationally, it promotes
process simplification and user-centred service design to improve
coordination. At the semantic level, it advocates for common data standards
and shared vocabularies. At the technical level, it encourages the reuse of
infrastructures, services, and systems to reduce fragmentation. These
measures are effective when Member States adopt them consistently.

The EIF is structured around a set of core components that guide its
application. It includes 12 principles that define the overarching values of
interoperability, supported by 47 recommendations that provide actionable
guidance for implementation. A conceptual model underpins these elements,
offering a common reference for designing and evaluating digital services.
Across these components, the framework emphasises key themes such as
user-centricity, openness, reusability, data portability, inclusion, and
accessibility. These priorities reflect both policy objectives and practical
considerations in delivering public services.

The EIF is intended for use by public administrations, as well as European
institutions. Its broad applicability ensures that interoperability is
addressed consistently across governance layers, provided that organisations
adopt its principles and integrate them into their operational practices.

.. seealso::

   - `European Interoperability Framework – Implementation Strategy,
     COM(2017) 134 final
     <https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52017DC0134>`__
     (EUR-Lex), with the EIF in its Annex 2
   - `European Interoperability Framework
     <https://interoperable-europe.ec.europa.eu/collection/iopeu-monitoring/european-interoperability-framework-detail>`__
     on the Interoperable Europe Portal
   - `Interoperable Europe Act, Regulation (EU) 2024/903
     <https://eur-lex.europa.eu/eli/reg/2024/903/oj>`__ (EUR-Lex)

Overview of the European Interoperability Reference Architecture (EIRA)
-----------------------------------------------------------------------

The European Interoperability Reference Architecture (EIRA) provides a
structured foundation for designing interoperable digital public services
across European borders and sectors. EIRA is published on the
`Interoperable Europe Portal
<https://interoperable-europe.ec.europa.eu/collection/european-interoperability-reference-architecture-eira/solution/eira>`__
and specified in the `EIRA & eGovERA specification
<https://cartool-ec.github.io/online-documentation/>`__. This framework
applies to EIRA and eGovERA |eira-version|.

EIRA describes a solution through the four interoperability views of the
EIF (LOST), with the Technical view split into Application and
Infrastructure. This enables stakeholders to address interoperability from
complementary perspectives while maintaining a coherent overall design, and
supports both technical and non-technical audiences by separating concerns
without losing alignment. EIRA defines interoperability capabilities through
a structured set of `Architecture Building Blocks (ABBs)
<https://cartool-ec.github.io/online-documentation/architecture-building-blocks-abbs.html>`__.
These ABBs represent reusable components that encapsulate specific
functions, allowing architects to assemble solutions in a modular and
consistent manner.

EIRA also serves as a blueprint that incorporates best practices, standards,
and design guidelines. It provides a common reference for developing systems
that are scalable and interoperable by design. Its technology and
product-neutral positioning ensures that it remains adaptable across
different technical environments and avoids dependency on specific vendors.
The architecture is grounded in a Service-Oriented Architecture (SOA)
approach, which emphasises loosely coupled services and well-defined
interfaces. To ensure consistency in modelling and communication, EIRA
adopts ArchiMate® as its standard notation. This enables clear visual
representation of architectural elements and relationships, facilitating
collaboration among stakeholders with varying levels of technical expertise.

Building on this foundation, the eGovernment European Reference
Architecture (eGovERA) extends and refines EIRA by introducing greater
granularity and domain-specific detail. While EIRA focuses on high-level
meta-concepts, eGovERA develops these further by providing more detailed
architecture patterns and implementation guidance. This progression from
abstract to concrete enables organisations to move from conceptual design
to practical execution.

eGovERA aligns with EIRA’s core principles and structural approach,
ensuring continuity and avoiding divergence between strategic architecture
and implementation-level design. By enriching EIRA’s level 1 ABBs with
level 2 constructs and more detailed specifications, eGovERA supports
solution architects in addressing real-world requirements.

Together, EIRA and eGovERA serve a shared purpose: to enable public
administrations to design and deliver digital public services that are
interoperable by design. They support operational efficiency by promoting
reuse, standardisation, and consistent architectural practices. In
addition, they facilitate cross-border and cross-organisational
interoperability, which is essential for integrated public services within
the European Union.

Both frameworks are aligned with the principles and recommendations of the
European Interoperability Framework (EIF), ensuring coherence between policy
objectives and technical implementation. This alignment strengthens their
relevance and supports adoption across Member States.

.. seealso::

   - `EIRA on the Interoperable Europe Portal
     <https://interoperable-europe.ec.europa.eu/collection/european-interoperability-reference-architecture-eira/solution/eira>`__,
     for the model and its releases
   - eGovERA reference architectures on the Interoperable Europe Portal:
     `Business Agnostic
     <https://interoperable-europe.ec.europa.eu/collection/european-interoperability-reference-architecture-eira/solution/egovera-business-agnostic-0>`__,
     `Taxes
     <https://interoperable-europe.ec.europa.eu/collection/european-interoperability-reference-architecture-eira/solution/egovera-taxes>`__,
     `Customs
     <https://interoperable-europe.ec.europa.eu/collection/european-interoperability-reference-architecture-eira/solution/egovera-customs>`__
     and `Health
     <https://interoperable-europe.ec.europa.eu/collection/european-interoperability-reference-architecture-eira/solution/egovera-health>`__
   - `EIRA & eGovERA specification
     <https://cartool-ec.github.io/online-documentation/>`__, in particular
     `Conceptual Foundations
     <https://cartool-ec.github.io/online-documentation/conceptual-foundations.html>`__
     (what EIRA and eGovERA are),
     `Reference Architecture Views & Viewpoints
     <https://cartool-ec.github.io/online-documentation/reference-architecture-views-viewpoints.html>`__
     and `Architecture Building Blocks
     <https://cartool-ec.github.io/online-documentation/architecture-building-blocks-abbs.html>`__
