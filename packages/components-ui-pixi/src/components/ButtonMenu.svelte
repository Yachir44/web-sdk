<script lang="ts">
	import { Container, Graphics } from 'pixi-svelte';
		import { Button, type ButtonProps } from 'components-pixi';
			import { stateUi } from 'state-shared';

				import { UI_BASE_SIZE } from '../constants';
					import { getContext } from '../context';

						const props: Partial<Omit<ButtonProps, 'children'>> = $props();
							const context = getContext();
								const sizes = { width: UI_BASE_SIZE, height: UI_BASE_SIZE };

									const onpress = () => {
												context.eventEmitter.broadcast({ type: 'soundPressGeneral' });
														stateUi.menuOpen = true;
									};
									</script>

									<Button {...props} {sizes} {onpress}>
										{#snippet children({ center, hovered })}
												<Container {...center}>
															<Graphics
																			draw={(g) => {
																									const gold = hovered ? 0xfff0a0 : 0xf5c542;
																														g.circle(0, 0, 40).fill({ color: 0x0b0618, alpha: 0.95 });
																																			g.circle(0, 0, 40).stroke({ width: 4, color: gold });
																																								g.rect(-18, -16, 36, 6).fill({ color: gold });
																																													g.rect(-18, -3, 36, 6).fill({ color: gold });
																																																		g.rect(-18, 10, 36, 6).fill({ color: gold });
																			}}
																						/>
																								</Container>
																									{/snippet}
																									</Button>
																			}
									}