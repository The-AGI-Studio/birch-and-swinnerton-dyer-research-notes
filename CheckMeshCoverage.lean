import Init

namespace BSDMeshCoverage

/-- Consume successive labels, rejecting the first gap, duplicate, or relabelling. -/
def consume (start : Nat) : List Nat → Option Nat
  | [] => some start
  | label :: rest =>
      if label = start then consume (start+1) rest else none

inductive ExactCover : Nat → List Nat → Nat → Prop where
  | empty (start : Nat) : ExactCover start [] start
  | step {start stop : Nat} {rest : List Nat} :
      ExactCover (start+1) rest stop → ExactCover start (start :: rest) stop

theorem consumeSound {start stop : Nat} {labels : List Nat}
    (checked : consume start labels = some stop) : ExactCover start labels stop := by
  induction labels generalizing start with
  | nil =>
    have sameEnd : start = stop := Option.some.inj checked
    subst stop
    exact ExactCover.empty start
  | cons label rest ih =>
    by_cases correctLabel : label = start
    · subst label
      have tail : consume (start+1) rest = some stop := by
        simpa [consume] using checked
      exact ExactCover.step (ih tail)
    · simp [consume, correctLabel] at checked

theorem consumeComplete {start stop : Nat} {labels : List Nat}
    (covered : ExactCover start labels stop) : consume start labels = some stop := by
  induction covered with
  | empty start => rfl
  | step _ ih => simp [consume, ih]

theorem exactCoverCount {start stop : Nat} {labels : List Nat}
    (covered : ExactCover start labels stop) : start + labels.length = stop := by
  induction covered with
  | empty start => simp
  | step _ ih => simpa [Nat.add_comm, Nat.add_left_comm, Nat.add_assoc] using ih

structure Block where
  start : Nat
  count : Nat
  lower : Int
  upper : Int

-- The 47 supplied subtotals are the output of the Cycle 23 Python replay.
def blocks : List Block := [
  ⟨64, 64, -4941079466712, -4587146266949⟩,
  ⟨128, 64, -4890059676477, -4578960284714⟩,
  ⟨192, 64, 5512415670752, 5754891613687⟩,
  ⟨256, 64, 14484503351100, 14744516835396⟩,
  ⟨320, 64, 19122456127869, 19357314615342⟩,
  ⟨384, 64, 20150893045516, 20348494936405⟩,
  ⟨448, 64, 18964638163474, 19124914799738⟩,
  ⟨512, 64, 16698740274106, 16825947218791⟩,
  ⟨576, 64, 14086705663966, 14186236540105⟩,
  ⟨640, 64, 11540453657725, 11617548847350⟩,
  ⟨704, 64, 9259170243663, 9318439327717⟩,
  ⟨768, 64, 7315395080723, 7360693885007⟩,
  ⟨832, 64, 5712668324820, 5747127504851⟩,
  ⟨896, 64, 4420923861363, 4447036159924⟩,
  ⟨960, 64, 3396879950634, 3416603160723⟩,
  ⟨1024, 64, 2595048254839, 2609904528114⟩,
  ⟨1088, 64, 1973164933271, 1984328545341⟩,
  ⟨1152, 64, 1494450298192, 1502821591626⟩,
  ⟨1216, 64, 1128156162560, 1134422008033⟩,
  ⟨1280, 64, 849255999517, 853938243640⟩,
  ⟨1344, 64, 637761972619, 641255703784⟩,
  ⟨1408, 64, 477931317236, 480534765220⟩,
  ⟨1472, 64, 357495402562, 359433101652⟩,
  ⟨1536, 64, 266971762077, 268412380194⟩,
  ⟨1600, 64, 199079553533, 200149539244⟩,
  ⟨1664, 64, 148258275771, 149052257820⟩,
  ⟨1728, 64, 110280069750, 110868751251⟩,
  ⟨1792, 64, 81942267503, 82378399611⟩,
  ⟨1856, 64, 60826450325, 61149339313⟩,
  ⟨1920, 64, 45111365726, 45350263794⟩,
  ⟨1984, 64, 33428707475, 33605361996⟩,
  ⟨2048, 64, 24752594939, 24883157472⟩,
  ⟨2112, 64, 18315291004, 18411746145⟩,
  ⟨2176, 64, 13543175341, 13614408195⟩,
  ⟨2240, 64, 10008299544, 10060892158⟩,
  ⟨2304, 64, 7391808977, 7430633918⟩,
  ⟨2368, 64, 5456415122, 5485076737⟩,
  ⟨2432, 64, 4025730237, 4046893282⟩,
  ⟨2496, 64, 2968762926, 2984396209⟩,
  ⟨2560, 64, 2188324985, 2199882362⟩,
  ⟨2624, 64, 1612365328, 1620919356⟩,
  ⟨2688, 64, 1187519870, 1193862208⟩,
  ⟨2752, 64, 874282219, 878997848⟩,
  ⟨2816, 64, 643432382, 646950618⟩,
  ⟨2880, 64, 473372330, 476010043⟩,
  ⟨2944, 64, 348139640, 350130242⟩,
  ⟨3008, 64, 255954408, 257469716⟩]

def expandBlock (b : Block) : List Nat := (List.range b.count).map (fun k => b.start+k)

def blockLabels : List Block → List Nat
  | [] => []
  | block :: rest => expandBlock block ++ blockLabels rest

def observedLabels : List Nat := blockLabels blocks

def repeatFirstLabel (labels : List Nat) : List Nat :=
  match labels with
  | first :: _ :: rest => first :: first :: rest
  | other => other

theorem smallControls :
    consume 64 [64, 65] = some 66 ∧
    consume 64 [64, 66] = none ∧
    consume 64 [64, 64, 65] = none ∧
    consume 64 [64] ≠ some 66 := by
  decide

set_option maxRecDepth 12000 in
theorem suppliedMeshCoversRange : consume 64 observedLabels = some 3072 := by
  decide

theorem suppliedMeshHasExactCover : ExactCover 64 observedLabels 3072 :=
  consumeSound suppliedMeshCoversRange

theorem suppliedMeshHasExactCount : observedLabels.length = 3008 := by
  have total := exactCoverCount suppliedMeshHasExactCover
  exact Nat.add_left_cancel (show 64 + observedLabels.length = 64 + 3008 from total)

theorem repeatFirstLabelPreservesCount (labels : List Nat) :
    (repeatFirstLabel labels).length = labels.length := by
  cases labels with
  | nil => rfl
  | cons first rest => cases rest <;> rfl

set_option maxRecDepth 12000 in
theorem sameCountRelabellingRejected :
    (repeatFirstLabel observedLabels).length = observedLabels.length ∧
    consume 64 (repeatFirstLabel observedLabels) = none :=
  ⟨repeatFirstLabelPreservesCount observedLabels, by decide⟩

def lowerTotal : Int := blocks.foldl (fun total b => total + b.lower) 0

def upperTotal : Int := blocks.foldl (fun total b => total + b.upper) 0

def denominator : Int := 64 * 10^12

theorem subtotalReplay :
    blocks.length = 47 ∧
    blocks.all (fun b => b.count == 64 && decide (b.lower ≤ b.upper)) = true ∧
    lowerTotal = 151387912534730 ∧ upperTotal = 153695805100515 ∧
    denominator = 64000000000000 := by
  decide

#print axioms consumeSound
#print axioms consumeComplete
#print axioms exactCoverCount
#print axioms smallControls
#print axioms suppliedMeshCoversRange
#print axioms suppliedMeshHasExactCover
#print axioms suppliedMeshHasExactCount
#print axioms repeatFirstLabelPreservesCount
#print axioms sameCountRelabellingRejected
#print axioms subtotalReplay

end BSDMeshCoverage
