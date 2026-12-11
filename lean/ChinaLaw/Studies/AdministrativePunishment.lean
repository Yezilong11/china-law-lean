/-!
# Administrative Punishment Law: procedural state machine

This module formalizes the core decision and execution procedure of the 2021
Administrative Punishment Law.  It is intentionally narrower than the whole
law: facts, discretion, legal concepts and evidence sufficiency are represented
as Boolean inputs supplied by a surrounding case model.

The theorems establish procedural invariants of this model, not the correctness
of a real administrative decision.
-/

namespace ChinaLaw.Studies.AdministrativePunishment

open ChinaLaw

/-- Statutory deadlines in working days where article 85 applies. -/
def hearingRequestDeadline : Nat := 5       -- art. 64(1)
def hearingNoticeDeadline : Nat := 7        -- art. 64(2)
def absentServiceDeadline : Nat := 7        -- art. 61
def decisionDeadline : Nat := 90            -- art. 60
def finePaymentDeadline : Nat := 15         -- art. 67
def publicWithdrawalDeadline : Nat := 3     -- art. 48

theorem deadlines_match_statute :
    hearingRequestDeadline = 5 ∧ hearingNoticeDeadline = 7 ∧
    absentServiceDeadline = 7 ∧ decisionDeadline = 90 ∧
    finePaymentDeadline = 15 ∧ publicWithdrawalDeadline = 3 := by
  decide +kernel

/-- Article 51 permits summary decisions at a different threshold from article
68's on-site collection exception.  They must not be conflated. -/
def summaryDecisionCitizenLimit : Nat := 200
def summaryDecisionOrganizationLimit : Nat := 3000
def onSiteCollectionCitizenLimit : Nat := 100

theorem summary_and_collection_thresholds_are_distinct :
    summaryDecisionCitizenLimit = 200 ∧ summaryDecisionOrganizationLimit = 3000 ∧
    onSiteCollectionCitizenLimit = 100 ∧ onSiteCollectionCitizenLimit < summaryDecisionCitizenLimit := by
  decide +kernel

/-- Facts and procedural milestones of one ordinary-procedure case. -/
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

/-- Investigation and factual prerequisites (arts. 40, 54). -/
def investigationReady (s : CaseState) : Bool :=
  s.filed && s.investigated && s.factsClear && s.evidenceSufficient

/-- Notice, statement and defense prerequisites (arts. 44, 45, 62). -/
def noticeReady (s : CaseState) : Bool :=
  s.noticeGiven && (s.statementHeard || s.defenseWaived)

/-- A requested statutory hearing must be held before decision (arts. 63-65). -/
def hearingReady (s : CaseState) : Bool :=
  !s.hearingRequired || !s.hearingRequested || s.hearingHeld

/-- Required legal review must pass before decision (art. 58). -/
def reviewReady (s : CaseState) : Bool :=
  !s.legalReviewRequired || s.legalReviewPassed

/-- All modelled ordinary-procedure decision preconditions. -/
def canDecide (s : CaseState) : Bool :=
  s.investigationReady && s.noticeReady && s.hearingReady && s.reviewReady

def canServe (s : CaseState) : Bool := s.decisionMade
def canPayFine (s : CaseState) : Bool := s.decisionServed

/-- Procedural actions.  They do not decide factual or legal truth. -/
def fileCase (s : CaseState) : CaseState := { s with filed := true }
def finishInvestigation (s : CaseState) : CaseState := { s with investigated := true }
def giveNotice (s : CaseState) : CaseState := { s with noticeGiven := true }
def hearStatement (s : CaseState) : CaseState := { s with statementHeard := true }
def waiveDefense (s : CaseState) : CaseState := { s with defenseWaived := true }
def requestHearing (s : CaseState) : CaseState := { s with hearingRequested := true }
def holdHearing (s : CaseState) : CaseState := { s with hearingHeld := true }
def passLegalReview (s : CaseState) : CaseState := { s with legalReviewPassed := true }

def makeDecision (s : CaseState) : Option CaseState :=
  if s.canDecide then some { s with decisionMade := true } else none

def serveDecision (s : CaseState) : Option CaseState :=
  if s.canServe then some { s with decisionServed := true } else none

def payFine (s : CaseState) : Option CaseState :=
  if s.canPayFine then some { s with finePaid := true } else none

end CaseState

/-- No decision without completed investigation and clear, sufficient facts. -/
theorem decide_requires_investigation {s : CaseState}
    (h : s.canDecide = true) : s.investigated = true := by
  simp only [CaseState.canDecide, Bool.and_eq_true] at h
  have hr : s.investigationReady = true := h.1.1.1
  simp only [CaseState.investigationReady, Bool.and_eq_true] at hr
  exact hr.1.1.2

/-- No decision without prior notice. -/
theorem decide_requires_notice {s : CaseState}
    (h : s.canDecide = true) : s.noticeGiven = true := by
  simp only [CaseState.canDecide, Bool.and_eq_true] at h
  have hr : s.noticeReady = true := h.1.1.2
  simp only [CaseState.noticeReady, Bool.and_eq_true] at hr
  exact hr.1

/-- Statement or an explicit waiver is required before decision. -/
theorem decide_requires_statement_or_waiver {s : CaseState}
    (h : s.canDecide = true) : s.statementHeard || s.defenseWaived = true := by
  simp only [CaseState.canDecide, Bool.and_eq_true] at h
  have hr : s.noticeReady = true := h.1.1.2
  simp only [CaseState.noticeReady, Bool.and_eq_true] at hr
  exact hr.2

/-- A requested statutory hearing must be held before decision. -/
theorem decide_requires_requested_hearing {s : CaseState}
    (h : s.canDecide = true) (req : s.hearingRequired = true)
    (asked : s.hearingRequested = true) : s.hearingHeld = true := by
  simp only [CaseState.canDecide, Bool.and_eq_true] at h
  have hr : s.hearingReady = true := h.1.2
  simp [CaseState.hearingReady, req, asked] at hr
  exact hr

/-- Required legal review must pass before decision. -/
theorem decide_requires_legal_review {s : CaseState}
    (h : s.canDecide = true) (req : s.legalReviewRequired = true) :
    s.legalReviewPassed = true := by
  simp only [CaseState.canDecide, Bool.and_eq_true] at h
  have hr : s.reviewReady = true := h.2
  simp [CaseState.reviewReady, req] at hr
  exact hr

/-- Service requires a decision. -/
theorem serve_requires_decision {s : CaseState}
    (h : s.canServe = true) : s.decisionMade = true := h

/-- Payment requires service. -/
theorem payment_requires_service {s : CaseState}
    (h : s.canPayFine = true) : s.decisionServed = true := h

/-- Unclear facts block a decision. -/
theorem unclear_facts_block_decision {s : CaseState}
    (h : s.factsClear = false) : s.canDecide = false := by
  simp [CaseState.canDecide, CaseState.investigationReady, h]

/-- A decision cannot be produced from an uninvestigated state. -/
theorem no_decision_without_investigation {s : CaseState}
    (h : s.investigated = false) : s.makeDecision = none := by
  simp [CaseState.makeDecision, CaseState.canDecide, CaseState.investigationReady, h]

/-- A decision cannot be served before it exists. -/
theorem no_service_without_decision {s : CaseState}
    (h : s.decisionMade = false) : s.serveDecision = none := by
  simp [CaseState.serveDecision, CaseState.canServe, h]

/-- Fine payment cannot precede service. -/
theorem no_payment_without_service {s : CaseState}
    (h : s.decisionServed = false) : s.payFine = none := by
  simp [CaseState.payFine, CaseState.canPayFine, h]

end ChinaLaw.Studies.AdministrativePunishment
