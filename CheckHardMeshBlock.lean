import CheckFirstMeshBlock
import CheckMeshCoverage

open BSDFirstMeshBlock

namespace BSDHardMeshBlock

def width (block : BSDMeshCoverage.Block) : Int := block.upper - block.lower

set_option maxRecDepth 12000 in
theorem widestRemaining :
    (BSDMeshCoverage.blocks.drop 2).all (fun b => decide (width b < 311099391763)) = true := by
  decide

set_option maxRecDepth 12000 in
theorem reducedLogControl :
    (checkedLogNode 129 128 1).value = (700929320991, 700929321003) ∧
    (checkedLogNode 129 128 1).good = true ∧
    logCovers (logBounds 129 128 1) (roundLogNode (unitLogBounds 1 257)) = false := by
  decide

def qAt136 : Band := (508158663904, 508158664004)
def qAt144 : Band := (488320748616, 488320748724)
def qAt152 : Band := (469257282158, 469257282274)
def qAt160 : Band := (450938030961, 450938031084)
def qAt168 : Band := (433333941739, 433333941869)
def qAt176 : Band := (416417095412, 416417095547)
def qAt184 : Band := (400160662825, 400160662965)
def qAt192 : Band := (384538862205, 384538862351)

def chunk128 : ChunkResult := replayChunk 128 8 128 1 qAt128

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay128 : chunk128 = ⟨qAt136, (-992039818790, -941737913489), true⟩ := by
  decide

def chunk136 : ChunkResult := replayChunk 136 8 128 1 qAt136

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay136 : chunk136 = ⟨qAt144, (-934996487486, -887606830755), true⟩ := by
  decide

def chunk144 : ChunkResult := replayChunk 144 8 128 1 qAt144

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay144 : chunk144 = ⟨qAt152, (-845162039116, -800995498033), true⟩ := by
  decide

def chunk152 : ChunkResult := replayChunk 152 8 128 1 qAt152

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay152 : chunk152 = ⟨qAt160, (-728401946927, -687635195273), true⟩ := by
  decide

def chunk160 : ChunkResult := replayChunk 160 8 128 1 qAt160

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay160 : chunk160 = ⟨qAt168, (-590218956338, -552930779451), true⟩ := by
  decide

def chunk168 : ChunkResult := replayChunk 168 8 128 1 qAt168

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay168 : chunk168 = ⟨qAt176, (-435624291650, -401821807612), true⟩ := by
  decide

def chunk176 : ChunkResult := replayChunk 176 8 128 1 qAt176

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay176 : chunk176 = ⟨qAt184, (-269087017016, -238724861882), true⟩ := by
  decide

def chunk184 : ChunkResult := replayChunk 184 8 128 1 qAt184

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem replay184 : chunk184 = ⟨qAt192, (-94529119154, -67507398219), true⟩ := by
  decide

def hardSubtotal : Band := aggregate [chunk128, chunk136, chunk144, chunk152, chunk160, chunk168, chunk176, chunk184]

theorem hardBlockReplay : hardSubtotal = (-4890059676477, -4578960284714) := by
  unfold hardSubtotal
  rw [replay128, replay136, replay144, replay152, replay160, replay168, replay176, replay184] <;> decide

#print axioms replay128
#print axioms replay136
#print axioms replay144
#print axioms replay152
#print axioms replay160
#print axioms replay168
#print axioms replay176
#print axioms replay184
#print axioms hardBlockReplay

theorem firstBlockHandoff :
    chunk120.lastQ = qAt128 := by
  rw [replay120]

theorem widthReplay : hardSubtotal.2 - hardSubtotal.1 = 311099391763 := by
  rw [hardBlockReplay] <;> decide

theorem matchingSuppliedBlock :
    (BSDMeshCoverage.blocks[1]?).map
      (fun b => (b.start, b.count, b.lower, b.upper)) =
      some (128, 64, hardSubtotal.1, hardSubtotal.2) := by
  rw [hardBlockReplay] <;> decide

#print axioms widestRemaining
#print axioms reducedLogControl
#print axioms firstBlockHandoff
#print axioms widthReplay
#print axioms matchingSuppliedBlock

end BSDHardMeshBlock
