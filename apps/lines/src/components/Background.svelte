<script lang="ts">
import { Rectangle, Sprite } from 'pixi-svelte';
import { getContext } from '../game/context';
const context = getContext();
</script>
<Rectangle {...context.stateLayoutDerived.canvasSizes()} backgroundColor={0x000000} zIndex={-3} />
<Sprite key={context.stateLayoutDerived.layoutType() === "portrait" ? "bgPortrait" : "bgWide"} anchor={0.5} x={context.stateLayoutDerived.canvasSizes().width * 0.5} y={context.stateLayoutDerived.canvasSizes().height * 0.5} width={context.stateLayoutDerived.canvasSizes().width} height={context.stateLayoutDerived.canvasSizes().height} zIndex={-2} />
