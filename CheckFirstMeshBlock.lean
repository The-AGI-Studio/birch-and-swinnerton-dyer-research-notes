import CheckLogarithmCell

namespace BSDFirstMeshBlock

abbrev Band := BSDIntegrationCell.Band

def scale : Int := BSDIntegrationCell.scale

structure RationalBand where
  lower : Int
  upper : Int
  denominator : Int

def unitLogBounds (n d : Int) : RationalBand :=
  ⟨BSDLogarithmCell.logPartialNumerator n d, BSDLogarithmCell.logUpperNumerator n d,
    BSDLogarithmCell.logDenominator n d⟩

/-- At the node k/64, split off power copies of log(2) using base = 64 * 2^power. -/
def logBounds (k base power : Nat) : RationalBand :=
  let u := unitLogBounds (Int.ofNat k - Int.ofNat base) (Int.ofNat k + Int.ofNat base)
  if power = 0 then u else
    let logTwo := unitLogBounds 1 3
    ⟨u.lower * logTwo.denominator + Int.ofNat power * logTwo.lower * u.denominator,
      u.upper * logTwo.denominator + Int.ofNat power * logTwo.upper * u.denominator,
      u.denominator * logTwo.denominator⟩

def roundLogNode (bounds : RationalBand) : Band :=
  BSDExponentialInput.roundBand bounds.lower bounds.upper bounds.denominator scale

def logCovers (bounds : RationalBand) (grid : Band) : Bool :=
  decide (0 < bounds.denominator ∧ 0 ≤ bounds.lower ∧ bounds.lower ≤ bounds.upper ∧
    grid.1 * bounds.denominator ≤ scale * bounds.lower ∧
    scale * bounds.upper ≤ grid.2 * bounds.denominator)

def ordered (band : Band) : Bool := decide (band.1 ≤ band.2)

def addBands (left right : Band) : Band :=
  (left.1 + right.1, left.2 + right.2)

def productCovers (left right output : Band) : Bool :=
  let raw := BSDIntegrationCell.rawProduct left right
  decide (output.1 * scale ≤ raw.1 ∧ raw.2 ≤ output.2 * scale)

structure CheckedBand where
  value : Band
  good : Bool

def checkedProduct (left right : Band) : CheckedBand :=
  let output := BSDIntegrationCell.multiply left right
  ⟨output, ordered left && ordered right && productCovers left right output⟩

def checkedHorner (q : Band) : CheckedBand :=
  BSDIntegrationCell.coefficients.reverse.foldl (fun acc a =>
    let shifted := addBands acc.value (a * scale, a * scale)
    let step := checkedProduct shifted q
    ⟨step.value, acc.good && step.good⟩) ⟨(0, 0), true⟩

def checkedLogNode (k base power : Nat) : CheckedBand :=
  let bounds := logBounds k base power
  let grid := roundLogNode bounds
  ⟨grid, decide (0 < base ∧ base = 64 * 2^power ∧ base ≤ k ∧ k ≤ 2*base) &&
    logCovers bounds grid⟩

structure ChunkState where
  q : Band
  log : Band
  subtotal : Band
  good : Bool

structure ChunkResult where
  lastQ : Band
  subtotal : Band
  good : Bool
  deriving DecidableEq

def replayChunk (start count base power : Nat) (firstQ : Band) : ChunkResult :=
  let firstLog := checkedLogNode start base power
  let initial : ChunkState := ⟨firstQ, firstLog.value, (0, 0), firstLog.good⟩
  let finish := (List.range count).foldl (fun (state : ChunkState) offset =>
    let nextQ := checkedProduct state.q BSDIntegrationCell.step
    let rightLog := checkedLogNode (start + offset + 1) base power
    let polynomial := checkedHorner (nextQ.value.1, state.q.2)
    let logCell := (state.log.1, rightLog.value.2)
    let squaredLog := checkedProduct logCell logCell
    let contribution := checkedProduct squaredLog.value polynomial.value
    let decreasing := decide (0 ≤ nextQ.value.1 ∧ nextQ.value.1 ≤ state.q.1 ∧
      nextQ.value.2 ≤ state.q.2 ∧ 0 ≤ state.log.1)
    ⟨nextQ.value, rightLog.value, addBands state.subtotal contribution.value,
      state.good && nextQ.good && decreasing && rightLog.good && polynomial.good &&
        squaredLog.good && contribution.good⟩) initial
  ⟨finish.q, finish.subtotal, finish.good⟩

def aggregate (chunks : List ChunkResult) : Band :=
  chunks.foldl (fun acc chunk => addBands acc chunk.subtotal) (0, 0)

theorem exponentialInputsMatch :
    BSDIntegrationCell.qInitial = BSDExponentialInput.qOne ∧
    BSDIntegrationCell.step = BSDExponentialInput.qStep := by
  exact ⟨BSDExponentialInput.endpointReplay.1.symm,
    BSDExponentialInput.endpointReplay.2.1.symm⟩

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem priorCellControl :
    replayChunk 65 1 64 0 (723577370516, 723577370519) =
      ⟨(719984598714, 719984598719), (-860881370, -212464803), true⟩ := by
  decide

set_option maxRecDepth 12000 in
theorem secondLogNodeCovered : (checkedLogNode 66 64 0).good = true := by
  decide

def qAt72 : Band := (698799505337, 698799505352)
def qAt80 : Band := (671519196304, 671519196331)
def qAt88 : Band := (645303878381, 645303878421)
def qAt96 : Band := (620111975570, 620111975622)
def qAt104 : Band := (595903534952, 595903535015)
def qAt112 : Band := (572640163322, 572640163396)
def qAt120 : Band := (550284966302, 550284966385)
def qAt128 : Band := (528802489823, 528802489915)

def chunk64 : ChunkResult := replayChunk 64 8 64 0 BSDIntegrationCell.qInitial

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay64 : chunk64 = ⟨qAt72, (-38366015236, -25784784412), true⟩ := by
  decide

def chunk72 : ChunkResult := replayChunk 72 8 64 0 qAt72

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay72 : chunk72 = ⟨qAt80, (-195761450924, -164152297816), true⟩ := by
  decide

def chunk80 : ChunkResult := replayChunk 80 8 64 0 qAt80

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay80 : chunk80 = ⟨qAt88, (-406283884926, -362794603576), true⟩ := by
  decide

def chunk88 : ChunkResult := replayChunk 88 8 64 0 qAt88

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay88 : chunk88 = ⟨qAt96, (-612280502581, -561894538180), true⟩ := by
  decide

def chunk96 : ChunkResult := replayChunk 96 8 64 0 qAt96

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay96 : chunk96 = ⟨qAt104, (-784320206925, -730478251931), true⟩ := by
  decide

def chunk104 : ChunkResult := replayChunk 104 8 64 0 qAt104

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay104 : chunk104 = ⟨qAt112, (-909483314121, -854556406869), true⟩ := by
  decide

def chunk112 : ChunkResult := replayChunk 112 8 64 0 qAt112

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay112 : chunk112 = ⟨qAt120, (-984259891551, -929879306025), true⟩ := by
  decide

def chunk120 : ChunkResult := replayChunk 120 8 64 0 qAt120

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay120 : chunk120 = ⟨qAt128, (-1010324200448, -957606078140), true⟩ := by
  decide

def firstSubtotal : Band := aggregate [chunk64, chunk72, chunk80, chunk88, chunk96, chunk104, chunk112, chunk120]

theorem firstBlockReplay : firstSubtotal = (-4941079466712, -4587146266949) := by
  unfold firstSubtotal
  rw [replay64, replay72, replay80, replay88, replay96, replay104, replay112, replay120] <;> decide

#print axioms replay64
#print axioms replay72
#print axioms replay80
#print axioms replay88
#print axioms replay96
#print axioms replay104
#print axioms replay112
#print axioms replay120
#print axioms firstBlockReplay

#print axioms exponentialInputsMatch
#print axioms priorCellControl
#print axioms secondLogNodeCovered

end BSDFirstMeshBlock
