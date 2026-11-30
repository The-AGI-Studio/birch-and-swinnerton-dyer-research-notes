import CheckHardMeshBlock
import GeneratedMeshInput

open BSDFirstMeshBlock BSDGeneratedMeshInput

namespace BSDGeneratedMeshBlock

def advanceToBlock (count : Nat) : CheckedBand :=
  (List.range count).foldl (fun acc _ =>
    let next := checkedProduct acc.value BSDIntegrationCell.step
    ⟨next.value, acc.good && next.good⟩)
    ⟨BSDHardMeshBlock.qAt192, true⟩

theorem prefixStartsAtCheckedEnd :
    BSDHardMeshBlock.chunk184.lastQ = BSDHardMeshBlock.qAt192 :=
  congrArg ChunkResult.lastQ BSDHardMeshBlock.replay184

theorem inputShape :
    table.length = 8 ∧ 192 ≤ start ∧ start + 64 ≤ 3072 ∧ start % 64 = 0 ∧
    base = 64 * 2^power ∧ base ≤ start ∧ start + 64 ≤ 2*base := by
  decide

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem prefixReachesFirstCheckpoint :
    (advanceToBlock (start - 192)).value = firstQ ∧ (advanceToBlock (start - 192)).good = true := by
  decide

def checkpointBefore (index : Nat) : Option Band :=
  match index with
  | 0 => some firstQ
  | n+1 => (table[n]?).map Prod.fst

def actualChunk (index : Nat) : Option ChunkResult :=
  (checkpointBefore index).map (replayChunk (start + 8*index) 8 base power)

def expectedChunk (index : Nat) : Option ChunkResult :=
  (table[index]?).map fun row => ⟨row.1, row.2, true⟩

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay0 : actualChunk 0 = expectedChunk 0 := by
  decide

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay1 : actualChunk 1 = expectedChunk 1 := by
  decide

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay2 : actualChunk 2 = expectedChunk 2 := by
  decide

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay3 : actualChunk 3 = expectedChunk 3 := by
  decide

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay4 : actualChunk 4 = expectedChunk 4 := by
  decide

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay5 : actualChunk 5 = expectedChunk 5 := by
  decide

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay6 : actualChunk 6 = expectedChunk 6 := by
  decide

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay7 : actualChunk 7 = expectedChunk 7 := by
  decide

def sumChunks (chunks : List (Option ChunkResult)) : Option Band :=
  chunks.foldl (fun acc chunk => do
    let subtotal ← acc
    let row ← chunk
    pure (addBands subtotal row.subtotal)) (some (0, 0))

def actualSubtotal : Option Band :=
  sumChunks [actualChunk 0, actualChunk 1, actualChunk 2, actualChunk 3,
    actualChunk 4, actualChunk 5, actualChunk 6, actualChunk 7]

def expectedSubtotal : Option Band :=
  sumChunks ((List.range 8).map expectedChunk)

theorem blockReplay : actualSubtotal = expectedSubtotal := by
  unfold actualSubtotal
  rw [replay0, replay1, replay2, replay3, replay4, replay5, replay6, replay7] <;> decide

def previousSubtotal : Option Band :=
  (BSDMeshCoverage.blocks[(start - 64)/64]?).map fun row => (row.lower, row.upper)

theorem tableMatchesMesh : expectedSubtotal = previousSubtotal := by
  decide

theorem replayMatchesMesh : actualSubtotal = previousSubtotal :=
  blockReplay.trans tableMatchesMesh

#eval expectedSubtotal
#print axioms prefixStartsAtCheckedEnd
#print axioms inputShape
#print axioms prefixReachesFirstCheckpoint
#print axioms replay0
#print axioms replay1
#print axioms replay2
#print axioms replay3
#print axioms replay4
#print axioms replay5
#print axioms replay6
#print axioms replay7
#print axioms blockReplay
#print axioms tableMatchesMesh
#print axioms replayMatchesMesh

end BSDGeneratedMeshBlock
