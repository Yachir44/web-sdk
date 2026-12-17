<script lang="ts">
	import { stateUi } from 'state-shared';
	import { BLACK } from 'constants-shared/colors';
	import { MainContainer } from 'components-layout';
import { Container, Rectangle, Graphics, anchorToPivot } from "pixi-svelte";

	import { DESKTOP_BASE_SIZE, DESKTOP_BACKGROUND_WIDTH_LIST } from '../constants';
	import { getContext } from '../context';
	import type { LayoutUiProps } from '../types';

	const props: LayoutUiProps = $props();
	const context = getContext();
</script>

<Container x={20}>
	{@render props.gameName()}
</Container>

<Container x={context.stateLayoutDerived.canvasSizes().width - 20}>
	{@render props.logo()}
</Container>

<MainContainer standard alignVertical="bottom">
	<Container
		x={context.stateLayoutDerived.mainLayoutStandard().width * 0.5}
		y={context.stateLayoutDerived.mainLayoutStandard().height - DESKTOP_BASE_SIZE - 10}
		pivot={anchorToPivot({
			anchor: { x: 0.5, y: 0 },
			sizes: {
				height: DESKTOP_BASE_SIZE,
				width: DESKTOP_BACKGROUND_WIDTH_LIST.reduce((sum, width) => sum + width, 0),
			},
		})}
	>
<Rectangle x={900 - 520} y={DESKTOP_BASE_SIZE * 0.5 - 55} width={1000} height={110} backgroundColor={0x0b0618} alpha={0.9} />
<Rectangle x={1510 - 40} y={DESKTOP_BASE_SIZE * 0.5 - 55} width={80} height={110} backgroundColor={0x0b0618} alpha={0.9} />
<Container x={1430} y={DESKTOP_BASE_SIZE * 0.5 - 75} rotation={0.5}><Rectangle anchor={0.5} width={70} height={140} borderRadius={35} backgroundColor={0x0b0618} backgroundAlpha={0.9} /></Container>
<Container y={DESKTOP_BASE_SIZE * 0.5 - 40} x={620} scale={0.8}>
			{@render props.amountBalance({ stacked: true })}
		</Container>

<Container y={DESKTOP_BASE_SIZE * 0.5 - 40} x={900} scale={0.8}>
			{@render props.amountWin({ stacked: true })}
		</Container>
<Container y={DESKTOP_BASE_SIZE * 0.5 - 40} x={1230} scale={0.8}>
			{@render props.amountBet({ stacked: true })}
		</Container>

<Container y={DESKTOP_BASE_SIZE * 0.5 - 5} x={435} scale={0.8}>
			{@render props.buttonMenu({ anchor: 0.5 })}
		</Container>

		<Container y={DESKTOP_BASE_SIZE * 0.5} x={220 + 150} scale={0.8}>
			{@render props.buttonBuyBonus({ anchor: 0.5 })}
		</Container>
<Container y={DESKTOP_BASE_SIZE * 0.5 - 110} x={1449} scale={0.55}>
			{@render props.buttonAutoSpin({ anchor: 0.5 })}
		</Container>

<Container y={DESKTOP_BASE_SIZE * 0.5} x={1380} scale={1.2}>
			{@render props.buttonBet({ anchor: 0.5 })}
		</Container>

		<Container y={DESKTOP_BASE_SIZE * 0.5} x={160 + 150 * 6} scale={0.8}>
			{@render props.buttonTurbo({ anchor: 0.5 })}
		</Container>

<Container y={DESKTOP_BASE_SIZE * 0.5 + 28} x={1510} scale={0.8}>
			{@render props.buttonDecrease({ anchor: 0.5 })}
		</Container>

<Container y={DESKTOP_BASE_SIZE * 0.5 - 28} x={1510} scale={0.8}>
			{@render props.buttonIncrease({ anchor: 0.5 })}
		</Container>
	</Container>
</MainContainer>

{#if stateUi.menuOpen}
	<Rectangle
		eventMode="static"
		cursor="pointer"
		alpha={0.5}
		anchor={0.5}
		backgroundColor={BLACK}
		width={context.stateLayoutDerived.canvasSizes().width}
		height={context.stateLayoutDerived.canvasSizes().height}
		x={context.stateLayoutDerived.canvasSizes().width * 0.5}
		y={context.stateLayoutDerived.canvasSizes().height * 0.5}
		onpointerup={() => (stateUi.menuOpen = false)}
	/>

	<MainContainer standard alignVertical="bottom">
		<Container
			x={298}
y={context.stateLayoutDerived.mainLayoutStandard().height - DESKTOP_BASE_SIZE - 150}
		>
<Rectangle x={60} y={-450} width={300} height={560} borderRadius={20} backgroundColor={0x0b0618} backgroundAlpha={0.95} />
<Graphics draw={(g) => { g.poly([190, 110, 230, 110, 210, 140]).fill({ color: 0x0b0618, alpha: 0.95 }); }} />
			<Container scale={0.8} y={DESKTOP_BASE_SIZE * 0.5 - 150 - 170 * 3}>
				{@render props.buttonPayTable({ anchor: 0.5 })}
			</Container>

			<Container scale={0.8} y={DESKTOP_BASE_SIZE * 0.5 - 150 - 170 * 2}>
				{@render props.buttonGameRules({ anchor: 0.5 })}
			</Container>

			<Container scale={0.8} y={DESKTOP_BASE_SIZE * 0.5 - 150 - 170 * 1}>
				{@render props.buttonSettings({ anchor: 0.5 })}
			</Container>

			<Container scale={0.8} y={DESKTOP_BASE_SIZE * 0.5 - 150}>
				{@render props.buttonSoundSwitch({ anchor: 0.5 })}
			</Container>

			<Container scale={0.8} y={DESKTOP_BASE_SIZE * 0.5}>
				{@render props.buttonMenuClose({ anchor: 0.5 })}
			</Container>
		</Container>
	</MainContainer>
{/if}
