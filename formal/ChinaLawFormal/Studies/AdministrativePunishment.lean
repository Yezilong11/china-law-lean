/-!
# Administrative Punishment Law: ten kernel-checked formal statements

This is deliberately a small prototype.  It formalizes only procedural
preconditions of the ordinary procedure.  Factual and legal judgments are
abstract Boolean inputs; the theorems do not decide whether a real case satisfies
them.

The source-to-theorem index is in `formal/formalizations.json`.  The index is
provenance; the theorems below are the formal artifacts.
-/

namespace ChinaLawFormal.Studies.AdministrativePunishment

/-- Article 64(1): a hearing request must be made within five days after notice. -/
def hearingRequestDeadline : Nat := 5

/-- Abstract state of one ordinary-procedure case. -/
structure CaseState where
  filed : Bool := false
  investigated : Bool := false
  factsClear : Bool := false
  evidenceSufficient : Bool := false
  noticeGiven : Bool := false
  statementHeard : Bool := false
  defenseWaived : Bool := false
  hearingRequired : Bool := false
  hearingRequested : Bool := false
  hearingHeld : Bool := false
  legalReviewRequired : Bool := false
  legalReviewPassed : Bool := false
  decisionMade : Bool := false
  decisionServed : Bool := false
  finePaid : Bool := false
  deriving Repr, DecidableEq

namespace CaseState

/-- Articles 40 and 54: investigation and factual prerequisites. -/
def investigationReady (s : CaseState) : Bool :=
  s.investigated && s.factsClear && s.evidenceSufficient

/-- Articles 44, 45 and 62: notice plus statement/defense or lawful waiver. -/
def noticeReady (s : CaseState) : Bool :=
  s.noticeGiven && (s.statementHeard || s.defenseWaived)

/-- Articles 63 and 65: a requested statutory hearing must be held. -/
def hearingReady (s : CaseState) : Bool :=
  !s.hearingRequired || !s.hearingRequested || s.hearingHeld

/-- Article 58: required legal review must pass before decision. -/
def reviewReady (s : CaseState) : Bool :=
  !s.legalReviewRequired || s.legalReviewPassed

/-- All modelled ordinary-procedure decision preconditions. -/
def canDecide (s : CaseState) : Bool :=
  s.investigationReady && s.noticeReady && s.hearingReady && s.reviewReady

def canServe (s : CaseState) : Bool := s.decisionMade
def canPayFine (s : CaseState) : Bool := s.decisionServed

def makeDecision (s : CaseState) : Option CaseState :=
  if s.canDecide then some { s with decisionMade := true } else none

def serveDecision (s : CaseState) : Option CaseState :=
  if s.canServe then some { s with decisionServed := true } else none

def payFine (s : CaseState) : Option CaseState :=
  if s.canPayFine then some { s with finePaid := true } else none

end CaseState

/-- Article 40: unclear facts block an administrative punishment decision. -/
theorem unclear_facts_block_decision {s : CaseState}
    (h : s.factsClear = false) : s.canDecide = false := by
  simp [CaseState.canDecide, CaseState.investigationReady, h]

/-- Article 40: insufficient evidence blocks an administrative punishment decision. -/
theorem insufficient_evidence_block_decision {s : CaseState}
    (h : s.evidenceSufficient = false) : s.canDecide = false := by
  simp [CaseState.canDecide, CaseState.investigationReady, h]

/-- Articles 44 and 62: a decision requires prior notice. -/
theorem decide_requires_notice {s : CaseState}
    (h : s.canDecide = true) : s.noticeGiven = true := by
  simp only [CaseState.canDecide, Bool.and_eq_true] at h
  have hr : s.noticeReady = true := h.1.1.2
  simp only [CaseState.noticeReady, Bool.and_eq_true] at hr
  exact hr.1

/-- Articles 45 and 62: a decision requires statement/defense or lawful waiver. -/
theorem decide_requires_statement_or_waiver {s : CaseState}
    (h : s.canDecide = true) : s.statementHeard || s.defenseWaived = true := by
  simp only [CaseState.canDecide, Bool.and_eq_true] at h
  have hr : s.noticeReady = true := h.1.1.2
  simp only [CaseState.noticeReady, Bool.and_eq_true] at hr
  exact hr.2

/-- Articles 63 and 65: a requested statutory hearing must be held before decision. -/
theorem decide_requires_requested_hearing {s : CaseState}
    (h : s.canDecide = true) (req : s.hearingRequired = true)
    (asked : s.hearingRequested = true) : s.hearingHeld = true := by
  simp only [CaseState.canDecide, Bool.and_eq_true] at h
  have hr : s.hearingReady = true := h.1.2
  simp [CaseState.hearingReady, req, asked] at hr
  exact hr

/-- Article 58: required legal review must pass before decision. -/
theorem decide_requires_legal_review {s : CaseState}
    (h : s.canDecide = true) (req : s.legalReviewRequired = true) :
    s.legalReviewPassed = true := by
  simp only [CaseState.canDecide, Bool.and_eq_true] at h
  have hr : s.reviewReady = true := h.2
  simp [CaseState.reviewReady, req] at hr
  exact hr

/-- Article 61: service requires an existing decision. -/
theorem serve_requires_decision {s : CaseState}
    (h : s.canServe = true) : s.decisionMade = true := h

/-- Article 67: fine payment requires service of the decision. -/
theorem payment_requires_service {s : CaseState}
    (h : s.canPayFine = true) : s.decisionServed = true := h

/-- Article 54: no ordinary-procedure decision without completed investigation. -/
theorem no_decision_without_investigation {s : CaseState}
    (h : s.investigated = false) : s.makeDecision = none := by
  simp [CaseState.makeDecision, CaseState.canDecide, CaseState.investigationReady, h]

/-- Article 64(1): the hearing-request deadline is five days. -/
theorem hearing_request_deadline_is_five_days : hearingRequestDeadline = 5 := by
  decide +kernel

end ChinaLawFormal.Studies.AdministrativePunishment
