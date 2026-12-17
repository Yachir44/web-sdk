<script lang="ts">
	import { Container, Graphics } from 'pixi-svelte';
		import { Button, type ButtonProps } from 'components-pixi';
			import { stateBet, stateBetDerived, stateModal } from 'state-shared';

				import { getContext } from '../context';
					import { UI_BASE_SIZE } from '../constants';
						import ButtonBetAutoSpinsCounter from './ButtonBetAutoSpinsCounter.svelte';

							const props: Partial<Omit<ButtonProps, 'children'>> = $props();
								const context = getContext();
									const sizes = { width: UI_BASE_SIZE, height: UI_BASE_SIZE };
										const active = $derived(stateBetDerived.hasAutoBetCounter());
											const disabled = $derived.by(() => {
														if (stateBet.isSpaceHold) return true;
																if (!context.stateXstateDerived.isIdle() && !stateBetDerived.hasAutoBetCounter()) return true;
																		if (!stateBetDerived.isBetCostAvailable()) return true;
																				return false;
											});

												const stopAutoSpin = () => (stateBet.autoSpinsCounter = 0);
													const openModal = () => (stateModal.modal = { name: 'autoSpin' });
														const onpress = () => {
																	context.eventEmitter.broadcast({ type: 'soundPressGeneral' });
																			stateBetDerived.hasAutoBetCounter() ? stopAutoSpin() : openModal();
														};
														</script>

														<Button {...props} {sizes} {onpress} {disabled}>
															{#snippet children({ center, hovered })}
																	<Container {...center}>
																				<Graphics
																								draw={(g) => {
																														const gold = disabled ? 0x888888 : hovered || active ? 0xfff0a0 : 0xf5c542;
																																			g.circle(0, 0, 40).fill({ color: 0x0b0618, alpha: 0.95 });
																																								g.circle(0, 0, 40).stroke({ width: 4, color: gold });
g.arc(0, 0, 22, -2.9, -0.4).stroke({ width: 5, color: gold });
g.poly([24.5, 1.6, 12.0, -5.1, 28.6, -12.1]).fill({ color: gold });
g.arc(0, 0, 22, 0.24, 2.74).stroke({ width: 5, color: gold });
g.poly([-24.5, -1.6, -12.0, 5.1, -28.6, 12.1]).fill({ color: gold });
																								}}
																											/>
																														<ButtonBetAutoSpinsCounter />
																																</Container>
																																	{/snippet}
																																	</Button>
																								}
											})